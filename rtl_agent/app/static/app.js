// RTL Debug Studio front end. Plain JavaScript, no build step, works offline.
"use strict";
const $ = (s, root = document) => root.querySelector(s);
const $$ = (s, root = document) => [...root.querySelectorAll(s)];
const TOKEN = $("#app").dataset.token;
const S = {
  ws: null, caseId: null, recorded: false, files: [], changed: [], info: null,
  session: null, es: null, steps: {}, lastTool: {},
  code: { path: null, content: "", original: null, mode: "file", highlight: [], proposal: null },
  wave: { tb: "", mode: "current", radix: "hex", zoom: 1, cursor: null, selected: null, cache: {}, focus: [] },
};

// ------------------------------------------------------------------ helpers
async function api(path, body) {
  const opt = { headers: { "x-token": TOKEN } };
  if (body !== undefined) { opt.method = "POST"; opt.body = JSON.stringify(body); opt.headers["content-type"] = "application/json"; }
  const r = await fetch(path, opt);
  const data = await r.json().catch(() => ({ error: `HTTP ${r.status}` }));
  if (!r.ok || data.error) throw new Error(data.error || `HTTP ${r.status}`);
  return data;
}
const esc = (s) => String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
function el(tag, cls, html) { const e = document.createElement(tag); if (cls) e.className = cls; if (html !== undefined) e.innerHTML = html; return e; }
const timeline = () => $("#timeline");
function scrollDown() { const t = timeline(); t.scrollTop = t.scrollHeight; }
function toast(msg, kind = "") { timeline().appendChild(el("div", `notice ${kind}`, esc(msg))); scrollDown(); }
const enc = encodeURIComponent;
const tip = $("#tip");
function showTip(e, html) { tip.innerHTML = html; tip.classList.remove("hidden"); tip.style.left = Math.min(e.clientX + 14, innerWidth - 260) + "px"; tip.style.top = (e.clientY + 14) + "px"; }
function hideTip() { tip.classList.add("hidden"); }

// ------------------------------------------------------------------ models
const CLOUD = { openai: ["gpt-6-luna", "gpt-4o-mini", "gpt-6-sol"], anthropic: ["claude-haiku-5-5"] };
const PROVIDER_WORDS = { openai: "OpenAI", anthropic: "Anthropic", nvidia: "NVIDIA's hosted service", custom: "your model server" };
async function loadInfo() { S.info = await api("/api/info"); fillModels(); fillToolStatus(); }
function fillModels() {
  const info = S.info; if (!info) return;
  const sel = $("#modelSelect"); const prev = sel.value; sel.innerHTML = "";
  const add = (group, provider, models, label = (m) => m) => {
    if (!models.length) return;
    const g = el("optgroup"); g.label = group;
    for (const m of models) { const o = el("option", "", esc(label(m))); o.value = `${provider}|${m}`; g.appendChild(o); }
    sel.appendChild(g);
  };
  add("On this computer (LM Studio)", "lmstudio", info.local.lmstudio || []);
  add("On this computer (Ollama)", "ollama", info.local.ollama || []);
  if (S.recorded) add("Recorded run (no key, works offline)", "replay", ["gpt-6-luna"], () => "GPT-6 Luna, recorded Dec 2");
  add("Cloud (OpenAI)", "openai", info.cloud.openai ? CLOUD.openai : []);
  add("Cloud (Anthropic)", "anthropic", info.cloud.anthropic ? CLOUD.anthropic : []);
  add("Open models hosted by NVIDIA", "nvidia", info.cloud.nvidia ? info.nvidia_models : []);
  add("Your model server (e.g. a rented GPU)", "custom", info.cloud.custom ? [""] : [], () => "server's default model");
  if (!sel.options.length) { const o = el("option", "", "No model yet: start LM Studio or add a key in Settings"); o.value = ""; sel.appendChild(o); }
  const options = [...sel.options].map((o) => o.value);
  const want = `${info.defaults.provider}|${info.defaults.model}`;
  sel.value = options.includes(prev) ? prev : options.includes(want) ? want :
    (options.find((v) => v.startsWith("lmstudio|") || v.startsWith("ollama|")) || options.find((v) => v.startsWith("replay|")) || options[0]);
  updateMode();
}
function fillToolStatus() {
  const i = S.info;
  $("#toolStatus").innerHTML =
    `<div>Simulator (Icarus Verilog): <b>${i.tools.iverilog ? "found" : "missing"}</b></div>` +
    `<div>Formal proof tools (SymbiYosys, Yosys, Z3): <b>${i.tools.formal ? "found" : "not installed"}</b></div>` +
    `<div>Keys saved: ${["openai", "anthropic", "nvidia"].filter((k) => i.cloud[k]).map((k) => PROVIDER_WORDS[k]).join(", ") || "none"}` +
    `${i.cloud.custom ? ` · your server: <code>${esc(i.custom_url)}</code>` : ""}</div>`;
}
function selectedModel() { const [provider, model] = ($("#modelSelect").value || "|").split("|"); return { provider, model }; }
function updateMode() {
  const { provider } = selectedModel(); const b = $("#modeBadge"); b.className = "mode";
  if (provider === "lmstudio" || provider === "ollama") { b.textContent = "Local: your code stays on this computer"; b.classList.add("local"); }
  else if (provider === "replay") { b.textContent = "Replay of a recorded run, through the real tools"; b.classList.add("replay"); }
  else if (provider) { b.textContent = `Your code is sent to ${PROVIDER_WORDS[provider] || provider}`; b.classList.add("cloud"); }
  else b.textContent = "No model";
}
$("#modelSelect").addEventListener("change", updateMode);

// ------------------------------------------------------------------ designs and files
const CATEGORY = { ordinary: "Ordinary bugs", unclear: "Unclear requests", missing_info: "Missing information",
  tool_failure: "Tool failures", denied_approval: "Approval denied", interruption: "Crash and resume", injection: "Planted instructions" };
async function loadCases() {
  const { cases } = await api("/api/cases");
  const groups = {};
  for (const c of cases) (groups[c.category] ||= []).push(c);
  for (const [cat, list] of Object.entries(groups)) {
    const g = el("optgroup"); g.label = CATEGORY[cat] || cat;
    for (const c of list) {
      const o = el("option", "", esc(`${c.id}${c.split === "heldout" ? " (held out)" : ""}${c.recorded ? "" : ""}`));
      o.value = c.id; o.title = c.request; g.appendChild(o);
    }
    $("#caseSelect").appendChild(g);
  }
}
$("#caseSelect").addEventListener("change", async (e) => {
  const id = e.target.value; if (!id) return;
  try { const r = await api("/api/open", { case: id }); await setWorkspace(r.workspace, r.case, r.request, r.recorded); }
  catch (err) { toast(err.message, "security"); }
  e.target.value = "";
});
$("#openFolderBtn").addEventListener("click", async () => {
  let path = "";
  if (window.pywebview && window.pywebview.api) path = await window.pywebview.api.pick_folder();
  else path = prompt("Path of a design folder (it must contain an rtl/ folder):", "") || "";
  if (!path) return;
  try { const r = await api("/api/open", { path }); await setWorkspace(r.workspace, null, "", false); }
  catch (err) { alert(err.message); }
});
async function setWorkspace(ws, caseId, request, recorded) {
  Object.assign(S, { ws, caseId, recorded: !!recorded });
  S.wave.cache = {}; S.wave.selected = null; S.wave.cursor = null; S.wave.focus = [];
  $("#wsPath").textContent = ws; $("#wsPath").title = ws;
  if (request) $("#taskText").value = request;
  fillModels();
  await loadFiles();
  const rtl = S.files.find((f) => f.path.startsWith("rtl/"));
  if (rtl) await openFile(rtl.path);
  if (S.wave.tb) loadWave();
}
async function loadFiles() {
  if (!S.ws) return;
  const { files, changed } = await api(`/api/files?ws=${enc(S.ws)}`);
  S.files = files; S.changed = changed;
  const ul = $("#fileList"); ul.innerHTML = "";
  let dir = null;
  for (const f of files) {
    const d = f.path.includes("/") ? f.path.split("/")[0] : "";
    if (d !== dir) { dir = d; ul.appendChild(el("li", "dir", esc(DIRS[d] || d || "other"))); }
    const isChanged = changed.includes(f.path);
    const li = el("li", "", `<span class="dot ${f.writable ? "editable" : "locked"}"></span><span>${esc(f.path.split("/").slice(1).join("/") || f.path)}</span>${isChanged ? '<span class="tag changed">changed</span>' : ""}`);
    li.title = f.writable ? "The assistant may change this file, with your approval" : "Locked: the assistant cannot change this file";
    li.dataset.path = f.path;
    li.addEventListener("click", () => openFile(f.path));
    ul.appendChild(li);
  }
  const tbs = files.filter((f) => f.path.startsWith("tb/") && /\.s?v$/.test(f.path)).map((f) => f.path);
  $("#tbSelect").innerHTML = tbs.map((p) => `<option>${esc(p)}</option>`).join("") || "<option value=''>no testbench</option>";
  if (!tbs.includes(S.wave.tb)) S.wave.tb = tbs[0] || "";
  $("#tbSelect").value = S.wave.tb;
  markSelected();
}
const DIRS = { rtl: "rtl: the design", tb: "tb: tests (locked)", formal: "formal: proof rules (locked)", docs: "docs (locked)",
  agent_tests: "agent_tests: tests the assistant wrote" };
function markSelected() { $$("#fileList li").forEach((li) => li.classList.toggle("sel", li.dataset.path === S.code.path)); }

// ------------------------------------------------------------------ code view
const KW = /\b(module|endmodule|input|output|inout|wire|reg|logic|always|always_ff|always_comb|assign|begin|end|if|else|case|endcase|default|for|integer|parameter|localparam|posedge|negedge|initial|function|endfunction|assert|assume|cover|property|signed)\b/g;
function declaredSignals(text) {
  const names = new Set();
  const re = /\b(?:input|output|inout|wire|reg|logic)\b(?:\s+(?:wire|reg|logic|signed))*\s*(?:\[[^\]]*\]\s*)?([A-Za-z_]\w*(?:\s*,\s*[A-Za-z_]\w*)*)/g;
  let m; while ((m = re.exec(text))) m[1].split(",").forEach((n) => names.add(n.trim()));
  for (const s of S.wave.cache[waveKey("current")]?.signals || []) names.add(s.name.split(".").pop());
  return names;
}
function highlightLine(line, sigs) {
  let h = esc(line), tail = "";
  const ci = h.indexOf("//");
  if (ci >= 0) { tail = `<span class="com">${h.slice(ci)}</span>`; h = h.slice(0, ci); }
  h = h.replace(/(&quot;.*?&quot;)/g, '<span class="str">$1</span>')
    .replace(/(\$[a-z_]+)/g, '<span class="sys">$1</span>')
    .replace(/\b(\d+'[bdhosBDHOS][0-9a-fA-FxXzZ_]+|\d+)\b/g, '<span class="num">$1</span>')
    .replace(KW, '<span class="kw">$1</span>')
    .replace(/(^|[^\w>"'$])([A-Za-z_]\w*)(?![\w"])/g, (m, pre, id) => sigs.has(id) ? `${pre}<span class="sig" data-sig="${id}">${id}</span>` : m);
  return h + tail;
}
function renderCodeFile() {
  const c = S.code, sigs = declaredSignals(c.content);
  const lines = c.content.replace(/\n$/, "").split("\n");
  $("#codeView").innerHTML = lines.map((l, i) => `<span class="ln${c.highlight.includes(i + 1) ? " hl" : ""}" data-line="${i + 1}">${highlightLine(l, sigs) || " "}</span>`).join("");
  const first = $("#codeView .ln.hl"); if (first) first.scrollIntoView({ block: "center" });
}
// line diff (LCS) -> side-by-side rows
function diffRows(a, b) {
  const n = a.length, m = b.length, L = Array.from({ length: n + 1 }, () => new Int32Array(m + 1));
  for (let i = n - 1; i >= 0; i--) for (let j = m - 1; j >= 0; j--) L[i][j] = a[i] === b[j] ? L[i + 1][j + 1] + 1 : Math.max(L[i + 1][j], L[i][j + 1]);
  const ops = []; let i = 0, j = 0;
  while (i < n || j < m) {
    if (i < n && j < m && a[i] === b[j]) { ops.push(["=", i++, j++]); }
    else if (j < m && (i >= n || L[i][j + 1] >= L[i + 1][j])) ops.push(["+", null, j++]);
    else ops.push(["-", i++, null]);
  }
  const rows = []; let k = 0;
  while (k < ops.length) {
    if (ops[k][0] === "=") { rows.push({ l: ops[k][1], r: ops[k][2], t: "same" }); k++; continue; }
    const dels = [], adds = [];
    while (k < ops.length && ops[k][0] !== "=") { (ops[k][0] === "-" ? dels : adds).push(ops[k]); k++; }
    for (let x = 0; x < Math.max(dels.length, adds.length); x++) rows.push({ l: dels[x]?.[1] ?? null, r: adds[x]?.[2] ?? null, t: "chg" });
  }
  return rows;
}
function sideBySide(beforeText, afterText, beforeTitle, afterTitle) {
  const a = beforeText.replace(/\n$/, "").split("\n"), b = afterText.replace(/\n$/, "").split("\n");
  const sigs = declaredSignals(afterText);
  let h = `<div class="sbs"><div class="colhead">${esc(beforeTitle)}</div><div class="colhead">${esc(afterTitle)}</div>`;
  let firstChange = null;
  diffRows(a, b).forEach((row, idx) => {
    const L = row.l == null ? `<div class="cell blank"></div>` : `<div class="cell${row.t === "chg" ? " del" : ""}" data-n="${row.l + 1}">${highlightLine(a[row.l], sigs) || " "}</div>`;
    const R = row.r == null ? `<div class="cell blank"></div>` : `<div class="cell${row.t === "chg" ? " add" : ""}" data-n="${row.r + 1}">${highlightLine(b[row.r], sigs) || " "}</div>`;
    if (row.t === "chg" && firstChange == null) firstChange = idx;
    h += L + R;
  });
  return { html: h + "</div>", changed: firstChange != null };
}
function renderCode() {
  const c = S.code;
  $("#fileTitle").textContent = c.path || "No file selected";
  const canCompare = !!(c.proposal || (c.original != null && c.original !== c.content));
  const btn = $('#codeMode [data-mode="change"]'); btn.disabled = !canCompare;
  if (!canCompare && c.mode === "change") c.mode = "file";
  $$("#codeMode button").forEach((b) => b.classList.toggle("on", b.dataset.mode === c.mode));
  const isTb = (c.path || "").startsWith("tb/");
  $("#simBtn").classList.toggle("hidden", !isTb); $("#waveBtn").classList.toggle("hidden", !isTb);
  const note = $("#codeNote");
  if (c.mode === "change") {
    const r = c.proposal ? sideBySide(c.proposal.before, c.proposal.after, "Now", "Proposed (waiting for your approval)")
                         : sideBySide(c.original, c.content, "Before fix (as opened)", "After fix (now)");
    $("#codeView").innerHTML = r.html;
    note.classList.remove("hidden");
    note.textContent = c.proposal ? `The assistant wants to change ${c.path}. Red lines go, green lines come in. Nothing is written until you approve.`
                                  : `What changed in ${c.path} since you opened it. Red: removed. Green: added.`;
    const first = $("#codeView .cell.del, #codeView .cell.add"); if (first) first.scrollIntoView({ block: "center" });
  } else {
    note.classList.add("hidden");
    renderCodeFile();
  }
}
async function openFile(path, opts = {}) {
  try {
    const f = await api(`/api/file?ws=${enc(S.ws)}&path=${enc(path)}`);
    Object.assign(S.code, { path, content: f.content, original: f.original, highlight: opts.highlight || [], proposal: null,
      mode: opts.mode || "file" });
    renderCode(); markSelected();
    if (!opts.stay) showTab("code");
  } catch (err) { $("#codeView").innerHTML = `<p class="muted pad">${esc(err.message)}</p>`; }
}
$$("#codeMode button").forEach((b) => b.addEventListener("click", () => { if (!b.disabled) { S.code.mode = b.dataset.mode; renderCode(); } }));
$("#codeView").addEventListener("click", (e) => {
  const s = e.target.closest(".sig"); if (!s) return;
  addSignal(s.dataset.sig); showTab("wave");
});
$("#simBtn").addEventListener("click", async () => {
  const log = $("#simLog"); log.classList.remove("hidden"); log.textContent = "Running the simulator…";
  try { const r = await api("/api/simulate", { ws: S.ws, testbench: S.code.path }); log.textContent = `${r.result}\n\n${r.log}`; }
  catch (err) { log.textContent = err.message; }
});
$("#waveBtn").addEventListener("click", () => { S.wave.tb = S.code.path; $("#tbSelect").value = S.wave.tb; showTab("wave"); loadWave(); });

// ------------------------------------------------------------------ tabs and layout
function showTab(name) {
  $$(".tab").forEach((t) => t.classList.toggle("active", t.dataset.tab === name));
  $$(".pane").forEach((p) => p.classList.toggle("active", p.id === `pane-${name}`));
  if (name === "results") loadResults();
  if (name === "wave" && S.ws && !S.wave.cache[waveKey(S.wave.mode === "compare" ? "current" : S.wave.mode)]) loadWave();
}
$$(".tab").forEach((t) => t.addEventListener("click", () => showTab(t.dataset.tab)));
$("#wideBtn").addEventListener("click", () => { $("#app").classList.toggle("wide"); $("#wideBtn").title = $("#app").classList.contains("wide") ? "Show the conversation again" : "Make this panel wider"; drawWave(); });

// ------------------------------------------------------------------ waveform viewer
const waveKey = (which) => `${S.wave.tb}|${which}`;
async function fetchWave(which) {
  const k = waveKey(which);
  if (!S.wave.cache[k]) S.wave.cache[k] = await api("/api/wave", { ws: S.ws, testbench: S.wave.tb, which });
  return S.wave.cache[k];
}
async function loadWave() {
  if (!S.ws || !S.wave.tb) return;
  $("#waveStatus").textContent = "Running the simulation and capturing the waveform…";
  $("#vcdLink").href = `/api/vcd?ws=${enc(S.ws)}&testbench=${enc(S.wave.tb)}&which=${S.wave.mode === "original" ? "original" : "current"}&token=${TOKEN}`;
  try {
    if (S.wave.mode === "compare") await Promise.all([fetchWave("original"), fetchWave("current")]);
    else await fetchWave(S.wave.mode);
  } catch (err) { $("#waveStatus").textContent = err.message; return; }
  drawWave();
}
function bitsOf(v) { return /^[01]+$/.test(v) ? BigInt("0b" + v) : null; }
function fmtValue(v, width, radix) {
  if (v == null) return "";
  if (/[xz]/.test(v)) return width === 1 ? v : (v.length === 1 ? v.repeat(Math.ceil(width / 4)) : "x");
  const n = bitsOf(v); if (n == null) return v;
  if (radix === "bin") return v;
  if (radix === "dec") return n.toString(10);
  return n.toString(16).padStart(Math.ceil(width / 4), "0");
}
function sigList(data) {
  if (!data || !data.ok) return [];
  if (!S.wave.selected) S.wave.selected = new Set(data.signals.filter((s) => s.group === "tb" && s.name !== "rst").map((s) => s.name));
  return data.signals.filter((s) => S.wave.selected.has(s.name));
}
function addSignal(name) {
  const data = S.wave.cache[waveKey("current")] || S.wave.cache[waveKey("original")];
  const sig = data?.signals.find((s) => s.name === name || s.name.split(".").pop() === name);
  if (!S.wave.selected) S.wave.selected = new Set();
  if (sig) { S.wave.selected.add(sig.name); S.wave.focus = [sig.name]; }
  loadWave();
}
function fillSigPanel(data) {
  const p = $("#sigPanel"); p.innerHTML = "";
  const groups = {};
  for (const s of data.signals) (groups[s.group] ||= []).push(s);
  for (const [g, list] of Object.entries(groups)) {
    p.appendChild(el("div", "grp", g === "tb" ? "Testbench signals" : `Inside the design (${esc(g)})`));
    for (const s of list) {
      const lab = el("label", "", `<input type="checkbox" ${S.wave.selected.has(s.name) ? "checked" : ""}> ${esc(s.name)}${s.width > 1 ? `[${s.width - 1}:0]` : ""}`);
      lab.querySelector("input").addEventListener("change", (e) => { e.target.checked ? S.wave.selected.add(s.name) : S.wave.selected.delete(s.name); drawWave(); });
      p.appendChild(lab);
    }
  }
}
function drawWave() {
  const W = S.wave, mode = W.mode;
  const cur = W.cache[waveKey("current")], org = W.cache[waveKey("original")];
  const main = mode === "original" ? org : cur;
  const base = mode === "compare" ? (cur || org) : main;
  if (!base) return;
  if (!base.ok) { $("#scope").innerHTML = `<p class="scope-empty">${esc(base.output || "could not capture a waveform")}</p>`; $("#waveStatus").textContent = "The design did not compile or simulate."; return; }
  const sigs = sigList(base);
  fillSigPanel(base);
  $$("#waveMode button").forEach((b) => b.classList.toggle("on", b.dataset.mode === mode));
  let rows = [], diffCycles = new Set(), firstDiff = null, diffSigs = [];
  if (mode === "compare" && cur && org && cur.ok && org.ok) {
    for (const s of sigs) {
      const o = org.signals.find((x) => x.name === s.name), c = cur.signals.find((x) => x.name === s.name);
      const d = new Set();
      const n = Math.max(o?.values.length || 0, c?.values.length || 0);
      for (let k = 0; k < n; k++) {  // unknown values (x/z, e.g. during reset) are not compared
        const a = o?.values[k] ?? "", b = c?.values[k] ?? "";
        if (a !== b && !/[xz]/.test(a + b)) { d.add(k); diffCycles.add(k); }
      }
      if (d.size) {
        diffSigs.push(s.name); const f = Math.min(...d); if (firstDiff == null || f < firstDiff.cycle) firstDiff = { cycle: f, sig: s.name };
        rows.push({ name: s.name, tag: "before", sig: o, diffs: d, dim: true });
        rows.push({ name: s.name, tag: "after", sig: c, diffs: d });
      } else rows.push({ name: s.name, sig: c || o, tag: "same" });
    }
    const count = Math.max(org.count, cur.count);
    $("#waveStatus").innerHTML = diffSigs.length
      ? `<b>Before fix:</b> ${pillText(org.result)} &nbsp; <b>After fix:</b> ${pillText(cur.result)} &nbsp; ${diffSigs.length} signal${diffSigs.length > 1 ? "s" : ""} behave differently. The first difference is <b>${esc(firstDiff.sig)}</b> at cycle ${firstDiff.cycle}.`
      : `<b>Before fix:</b> ${pillText(org.result)} &nbsp; <b>After fix:</b> ${pillText(cur.result)} &nbsp; No difference in the shown signals over ${count} cycles.`;
    if (firstDiff && W.cursor == null) { W.cursor = firstDiff.cycle; W.focus = [firstDiff.sig]; }
  } else {
    rows = sigs.map((s) => ({ name: s.name, sig: s }));
    $("#waveStatus").innerHTML = `<b>${mode === "original" ? "Before fix (the design as opened)" : "Now"}:</b> ${pillText(main.result)} &nbsp; ${main.count} ${main.unit === "cycle" ? "clock cycles, sampled just before each rising edge" : "time points"}${main.truncated ? " (first 400)" : ""}. Click a cycle to read every value; click a signal name to find the code that drives it.`;
  }
  const count = Math.max(...rows.map((r) => r.sig?.values.length || 0), 1);
  $("#scope").innerHTML = renderScope(rows, count, { clock: base.unit === "cycle", diffCycles, radix: W.radix, zoom: W.zoom, cursor: W.cursor, focus: W.focus });
  wireScope(rows);
}
function pillText(r) { return `<span class="pill ${r === "PASSED" ? "pass" : r === "FAILED" ? "fail" : "warn"}">${esc(r === "PASSED" ? "TEST PASSED" : r === "FAILED" ? "TEST FAILED" : r || "?")}</span>`; }
function renderScope(rows, count, o) {
  const NW = 196, LH = 30, top = 28;
  const avail = (o.width || $("#scope").clientWidth || 640) - NW - 24;
  const CW = Math.max(14, Math.round(Math.min(110, Math.max(40, avail / Math.max(count, 1))) * (o.zoom || 1)));
  const clockRows = o.clock ? 1 : 0;
  const H = top + (rows.length + clockRows) * LH + 10, W = NW + count * CW + 16;
  const xc = (k) => NW + k * CW;
  let svg = `<svg width="${W}" height="${H}" role="img" aria-label="Waveform">`;
  svg += `<rect x="0" y="0" width="${NW - 6}" height="${H}" fill="#0B1619"/>`;
  for (const k of o.diffCycles || []) svg += `<rect x="${xc(k)}" y="${top - 4}" width="${CW}" height="${H - top}" fill="var(--mismatch)" opacity=".45"/>`;
  for (let k = 0; k <= count; k++) {
    svg += `<line x1="${xc(k)}" x2="${xc(k)}" y1="${top - 6}" y2="${H}" stroke="var(--scope-grid)"/>`;
    if (k < count && (CW >= 26 || k % 5 === 0)) svg += `<text class="cyc" x="${xc(k) + CW / 2}" y="16" text-anchor="middle">${k}</text>`;
  }
  let y = top;
  if (o.clock) {
    let d = `M${NW},${y + LH - 8}`;
    for (let k = 0; k < count; k++) d += ` V${y + 4} H${xc(k) + CW / 2} V${y + LH - 8} H${xc(k + 1)}`;
    svg += `<text class="name" x="10" y="${y + LH / 2 + 4}">clk</text><path d="${d}" fill="none" stroke="#5C7C78" stroke-width="1.5"/>`;
    y += LH;
  }
  rows.forEach((r, j) => {
    const hi = y + 5, lo = y + LH - 8, mid = (hi + lo) / 2, s = r.sig;
    const focused = (o.focus || []).includes(r.name);
    if (focused) svg += `<rect x="0" y="${y}" width="${W}" height="${LH}" fill="#43D1C2" opacity=".08"/>`;
    const label = r.tag ? `${r.name}` : r.name;
    svg += `<text class="name" data-row="${j}" x="10" y="${mid + 4}">${esc(label.length > 17 ? label.slice(0, 16) + "…" : label)}</text>`;
    const tagged = r.tag && r.tag !== "same";
    if (tagged) svg += `<text class="lane-tag" x="${NW - 12}" y="${mid - 6}" text-anchor="end">${r.tag === "before" ? "before fix" : "after fix"}</text>`;
    if (o.cursor != null && s) svg += `<text class="val" x="${NW - 12}" y="${mid + (tagged ? 9 : 4)}" text-anchor="end">${esc(fmtValue(s.values[o.cursor], s.width, o.radix))}</text>`;
    const color = r.dim ? "var(--before)" : "var(--trace)";
    if (!s) { svg += `<text class="lane-tag" x="${NW + 8}" y="${mid + 4}">not in this design</text>`; y += LH; return; }
    for (const k of r.diffs || []) svg += `<rect x="${xc(k)}" y="${y + 2}" width="${CW}" height="${LH - 4}" fill="var(--mismatch)"/>`;
    if (s.width === 1) {
      let d = "", xs = [];
      s.values.forEach((v, k) => {
        const yy = v === "1" ? hi : v === "0" ? lo : mid;
        d += (k === 0 ? `M${xc(k)},${yy}` : ` V${yy}`) + ` H${xc(k + 1)}`;
        if (!/^[01]$/.test(v)) xs.push(k);
      });
      svg += `<path d="${d}" fill="none" stroke="${color}" stroke-width="2"/>`;
      for (const k of xs) svg += `<rect x="${xc(k) + 1}" y="${hi}" width="${CW - 2}" height="${lo - hi}" fill="#8C3B34" opacity=".55"/>`;
    } else {
      let k0 = 0;
      for (let k = 1; k <= s.values.length; k++) {
        if (k === s.values.length || s.values[k] !== s.values[k0]) {
          const x0 = xc(k0) + 1, x1 = xc(k) - 1, v = s.values[k0], e = Math.min(5, (x1 - x0) / 3);
          const bad = /[xz]/.test(v);
          svg += `<path d="M${x0},${mid} L${x0 + e},${hi} H${x1 - e} L${x1},${mid} L${x1 - e},${lo} H${x0 + e} Z" fill="${bad ? "#8C3B34" : r.dim ? "#E9A797" : "var(--bus)"}" opacity=".95"/>`;
          const txt = fmtValue(v, s.width, o.radix);
          if ((x1 - x0) > txt.length * 7 + 6) svg += `<text class="busv" x="${(x0 + x1) / 2}" y="${mid + 4}" text-anchor="middle">${esc(txt)}</text>`;
          k0 = k;
        }
      }
    }
    y += LH;
  });
  if (o.cursor != null) svg += `<line x1="${xc(o.cursor) + CW / 2}" x2="${xc(o.cursor) + CW / 2}" y1="${top - 6}" y2="${H}" stroke="var(--cursor)" stroke-width="1.5" stroke-dasharray="4 3"/>` +
    `<text class="val" x="10" y="17">values at cycle ${o.cursor}</text>`;
  svg += `<rect class="hit" x="${NW}" y="0" width="${count * CW}" height="${H}" fill="transparent" data-cw="${CW}" data-nw="${NW}" data-top="${top}" data-lh="${LH}" data-clock="${clockRows}"/>`;
  return svg + "</svg>";
}
function wireScope(rows) {
  const hit = $("#scope .hit"); if (!hit) return;
  const CW = +hit.dataset.cw, NW = +hit.dataset.nw, top = +hit.dataset.top, LH = +hit.dataset.lh, clk = +hit.dataset.clock;
  const at = (e) => { const r = hit.ownerSVGElement.getBoundingClientRect(); return { k: Math.floor((e.clientX - r.left - NW) / CW), row: Math.floor((e.clientY - r.top - top) / LH) - clk }; };
  hit.addEventListener("click", (e) => { S.wave.cursor = Math.max(0, at(e).k); drawWave(); });
  hit.addEventListener("mousemove", (e) => {
    const { k, row } = at(e); const r = rows[row];
    if (!r || !r.sig || k < 0 || k >= r.sig.values.length) return hideTip();
    showTip(e, `cycle ${k} · ${esc(r.name)}${r.tag ? ` (${r.tag})` : ""} = ${esc(fmtValue(r.sig.values[k], r.sig.width, S.wave.radix))}`);
  });
  hit.addEventListener("mouseleave", hideTip);
  $$("#scope .name[data-row]").forEach((t) => t.addEventListener("click", () => showDrivers(rows[+t.dataset.row].name)));
}
async function showDrivers(name) {
  const box = $("#driverBox");
  S.wave.focus = [name]; drawWave();
  try {
    const { drivers } = await api(`/api/drivers?ws=${enc(S.ws)}&signal=${enc(name)}`);
    box.classList.remove("hidden");
    if (!drivers.length) { box.innerHTML = `<span><b>${esc(name)}</b> is driven by the testbench, not by the design.</span>`; return; }
    const d = drivers[0];
    box.innerHTML = `<span><b>${esc(name)}</b> is driven by <code>${esc(d.path)}</code> line ${d.line}:</span><code>${esc(d.text)}</code>` +
      `<button class="btn small" id="toDriver">Show in code</button>`;
    $("#toDriver").addEventListener("click", () => openFile(d.path, { highlight: drivers.filter((x) => x.path === d.path).map((x) => x.line) }));
  } catch (err) { box.classList.remove("hidden"); box.textContent = err.message; }
}
$$("#waveMode button").forEach((b) => b.addEventListener("click", () => { S.wave.mode = b.dataset.mode; S.wave.cursor = null; loadWave(); }));
$("#tbSelect").addEventListener("change", (e) => { S.wave.tb = e.target.value; S.wave.selected = null; loadWave(); });
$("#radixSelect").addEventListener("change", (e) => { S.wave.radix = e.target.value; drawWave(); });
$("#zoomIn").addEventListener("click", () => { S.wave.zoom = Math.min(4, S.wave.zoom * 1.4); drawWave(); });
$("#zoomOut").addEventListener("click", () => { S.wave.zoom = Math.max(0.3, S.wave.zoom / 1.4); drawWave(); });
$("#sigBtn").addEventListener("click", () => $("#sigPanel").classList.toggle("hidden"));

// ------------------------------------------------------------------ proof view
function parseTable(text) {
  const lines = (text || "").split("\n").filter((l) => l.includes("|"));
  if (lines.length < 2) return null;
  const head = lines[0].split("|").map((x) => x.trim());
  const body = lines.slice(1).filter((l) => !/^-+$/.test(l.replace(/\|/g, "").trim()) && /\d/.test(l.split("|")[0]));
  const rowsV = body.map((l) => l.split("|").map((x) => x.trim()));
  const signals = head.slice(1).map((name, i) => {
    const values = rowsV.map((r) => r[i + 1] ?? "");
    const isBit = values.every((v) => ["0", "1", "x", "z"].includes(v));
    return { name, width: isBit ? 1 : 8, values: values.map((v) => (isBit ? v : (/^\d+$/.test(v) ? BigInt(v).toString(2) : v))) };
  });
  return { signals, count: rowsV.length };
}
function renderProof(r, which = "current") {
  const v = r.result, cls = v === "PROVEN" ? "pass" : v === "FAILED" ? "fail" : "other";
  const words = { PROVEN: "Proven for every input sequence", FAILED: "Proof failed: the solver found a counterexample",
    NO_PROPERTIES: "No proof rules for this design", UNAVAILABLE: "Proof tools not installed", UNKNOWN: "No answer from the proof tool" };
  let h = `<div class="verdict ${cls}">${esc(words[v] || v)}</div><p class="muted">${which === "original" ? "Design before the fix. " : ""}${esc(r.output || "")}</p>`;
  const bad = (r.failed_assertions || []);
  for (const a of bad) h += `<div class="assert">line ${esc(a.line)}: ${esc(a.assertion)}</div>`;
  if (r.properties) {
    const badLines = new Set(bad.map((a) => +a.line));
    const sigs = declaredSignals(r.properties);
    h += `<h4>The engineer's properties (${esc(r.file || "formal/")}, locked)</h4><div class="code">` +
      r.properties.replace(/\n$/, "").split("\n").map((l, i) => `<span class="ln${badLines.has(i + 1) ? " hl" : ""}">${highlightLine(l, sigs) || " "}</span>`).join("") + "</div>";
  }
  const cex = parseTable(r.counterexample);
  if (cex && cex.count) {
    const step = Math.min(cex.count - 1, Math.max(0, ...bad.map((a) => +a.step || 0)));
    h += `<h4>Counterexample: the input sequence that breaks the property. The property fails at step ${step} (marked).</h4>` +
      `<div class="scope">${renderScope(cex.signals.map((s) => ({ name: s.name, sig: s })), cex.count,
        { clock: false, radix: "dec", zoom: 1, cursor: step, diffCycles: new Set([step]), width: $("#proofView").clientWidth - 30 })}</div>`;
  }
  $("#proofView").innerHTML = h;
}
async function runProof(which) {
  if (!S.ws) return;
  showTab("proof");
  $("#proofView").innerHTML = `<p class="muted">Running SymbiYosys on the ${which === "original" ? "design before the fix" : "current design"}…</p>`;
  try { renderProof(await api("/api/formal", { ws: S.ws, which }), which); } catch (err) { $("#proofView").textContent = err.message; }
}
$("#proofRun").addEventListener("click", () => runProof("current"));
$("#proofOrig").addEventListener("click", () => runProof("original"));

// ------------------------------------------------------------------ results
async function loadResults() {
  $("#dashLink").href = `/dashboard?token=${TOKEN}`;
  let { results, dashboard } = await api("/api/results");
  const order = { baseline: 0, agent_v1: 1, agent_v2: 2, agent_v3: 3 };
  results = results.filter((r) => r.tag.startsWith("final") || /_k\d+$/.test(r.tag))
    .sort((a, b) => (b.tag.startsWith("final") - a.tag.startsWith("final")) || (order[a.system] - order[b.system]));
  $("#dashLink").classList.toggle("hidden", !dashboard);
  if (!results.length) { $("#resultsView").innerHTML = `<p class="muted">No evaluation results yet. Run <code>bash scripts/run_final.sh</code>.</p>`; return; }
  const pct = (x) => (x == null ? "" : `${Math.round(x * 100)}%`);
  const label = { baseline: "Baseline (one call)", agent_v1: "Agent v1", agent_v2: "Agent v2 (verify guard)", agent_v3: "Agent v3 (+ waveforms, proof)" };
  $("#resultsView").innerHTML = `<table><tr><th>System</th><th>Model</th><th class="num">Cases</th><th class="num">Pass</th><th class="num">pass^k</th><th class="num">Held out</th><th class="num">Wrong "fixed"</th><th class="num">Cost</th></tr>` +
    results.map((r) => `<tr class="${r.tag.startsWith("final") && r.system === "agent_v3" ? "final-row" : ""}"><td>${esc(label[r.system] || r.system)}</td>` +
      `<td>${esc((r.model || "").split("/").pop())}${r.harness === "small" ? " (local mode)" : ""}</td><td class="num">${r.cases ?? ""}</td>` +
      `<td class="num">${pct(r.pass_rate)}</td><td class="num">${pct(r.pass_hat_k)}</td><td class="num">${pct(r.heldout)}</td>` +
      `<td class="num">${r.false_fixed ?? ""}</td><td class="num">${r.cost ? "$" + r.cost.toFixed(2) : "$0"}</td></tr>`).join("") + `</table>` +
    `<p class="muted">pass^k: the share of cases fixed in every one of k tries, which measures reliability. Wrong "fixed": the assistant said fixed but the hidden test failed.</p>`;
}

// ------------------------------------------------------------------ running the agent
const TOOL_WORDS = { list_files: "Listed the files", read_file: "Read", lint_verilog: "Checked the syntax", run_simulation: "Ran the test",
  read_waveform: "Read the waveform", run_formal: "Ran the formal proof", add_regression_test: "Wrote a regression test",
  propose_patch: "Proposed a change to", ask_user: "Asked you", finish: "Finished" };
const argText = (name, a = {}) => a.path || a.testbench || a.name || a.status || a.question || (name === "run_formal" ? "formal/*.sv" : "");

$("#taskForm").addEventListener("submit", async (e) => {
  e.preventDefault();
  if (!S.ws) { alert("Open a design folder or choose an example first."); return; }
  const { provider, model } = selectedModel();
  if (!provider) { $("#settingsDlg").showModal(); return; }
  $("#welcome")?.remove(); timeline().innerHTML = ""; S.steps = {}; S.lastTool = {};
  $("#runBtn").disabled = true; $("#runBtn").textContent = "Working…"; $("#stopBtn").classList.remove("hidden");
  try {
    const pace = +new URLSearchParams(location.search).get("pace") || undefined;  // replay speed, for demos
    const r = await api("/api/run", { ws: S.ws, case: S.caseId, request: $("#taskText").value, provider, model, variant: $("#variantSelect").value, pace });
    S.session = r.session; listen(r.session);
  } catch (err) { toast(err.message, "security"); endRun(); }
});
$("#stopBtn").addEventListener("click", () => S.session && api("/api/stop", { session: S.session }).catch(() => {}));
function endRun() { $("#runBtn").disabled = false; $("#runBtn").textContent = "Find and fix the bug"; $("#stopBtn").classList.add("hidden"); loadFiles(); loadHistory(); }
function listen(sid) {
  if (S.es) S.es.close();
  const es = S.es = new EventSource(`/api/events?session=${sid}&token=${TOKEN}`);
  es.onmessage = (m) => handle(JSON.parse(m.data));
  es.addEventListener("end", () => { es.close(); endRun(); });
}
function stepBox(n) {
  if (S.steps[n]) return S.steps[n];
  const box = el("div", "step", `<div class="step-n">${n}</div><div class="step-body"></div>`);
  timeline().appendChild(box);
  return (S.steps[n] = box.querySelector(".step-body"));
}
const near = (n) => (n && S.steps[n]) || timeline();
function pill(r) {
  if (!r) return "";
  const cls = /NOT|FAIL|ERROR|DENIED|TIMEOUT/.test(r) ? "fail" : /PASS|PROVEN|WRITTEN|OK/.test(r) ? "pass" : /BLOCKED|UNKNOWN|NO_PROP|UNAVAIL/.test(r) ? "warn" : "";
  return `<span class="pill ${cls}">${esc(r.replace(/_/g, " "))}</span>`;
}
function handle(ev) {
  const t = timeline();
  switch (ev.kind) {
    case "started":
      t.appendChild(el("div", "run-head",
        (ev.replay ? `<span class="pill warn">Recorded run, replayed through the real tools</span>` : `<span class="pill ${ev.offline ? "pass" : "info"}">${ev.offline ? "Local model" : "Cloud model"}</span>`) +
        `<span class="mono">${esc(String(ev.model).replace(/^replay:.*/, "gpt-6-luna"))}</span><span class="pill">${ev.variant === "v3" ? "simulation, waveforms, proof" : "simulation"}</span>` +
        (ev.harness === "small" ? `<span class="pill">local mode for small models</span>` : "")));
      break;
    case "trace_model_call": {
      const body = stepBox(ev.step);
      if (ev.text && ev.text.trim()) body.appendChild(el("div", "think", esc(ev.text.trim().slice(0, 300))));
      for (const c of ev.tool_calls || []) {
        const row = el("div", "act", `<span class="what">${esc(TOOL_WORDS[c.name] || c.name)}</span><span class="arg">${esc(argText(c.name, c.arguments))}</span><span class="res"></span>`);
        const det = el("div", "act-detail hidden");
        row.addEventListener("click", () => det.classList.toggle("hidden"));
        body.append(row, det);
        S.lastTool[`${ev.step}:${c.name}`] = { row, det, args: c.arguments };
      }
      if (!(ev.tool_calls || []).length) body.appendChild(el("div", "think", "(no action this step)"));
      break;
    }
    case "tool_output": {
      const slot = S.lastTool[`${ev.step}:${ev.name}`], d = ev.data || {};
      if (slot) { if (d.result) slot.row.querySelector(".res").innerHTML = pill(d.result); slot.det.textContent = d.output || d.content || d.table || d.text || JSON.stringify(d, null, 2).slice(0, 3000); }
      if (ev.name === "read_waveform") {
        const tb = ev.args?.testbench; if (tb) { S.wave.tb = tb; $("#tbSelect").value = tb; }
        S.wave.mode = "current"; S.wave.cursor = null;
        S.wave.focus = (ev.args?.signals || "").split(",").map((x) => x.trim()).filter(Boolean);
        S.wave.cache = {}; showTab("wave"); loadWave();
        near(ev.step).appendChild(el("div", "notice guard", "The waveform the assistant just read is in the Waveform panel."));
      }
      if (ev.name === "run_formal") { renderProof(d); showTab("proof"); }
      if (ev.name === "read_file" && ev.args?.path && /^(rtl|tb|formal)\//.test(ev.args.path)) openFile(ev.args.path).catch(() => {});
      break;
    }
    case "trace_tool_call": {
      const slot = S.lastTool[`${ev.step}:${ev.name}`]; if (!slot) break;
      if (!ev.ok) { slot.row.querySelector(".res").innerHTML = pill("ERROR"); slot.det.textContent = ev.error || ""; break; }
      if (["propose_patch", "finish", "ask_user"].includes(ev.name)) slot.det.textContent = ev.result || "";
      if (ev.name === "propose_patch") slot.row.querySelector(".res").innerHTML =
        pill(/^Approved/.test(ev.result || "") ? "WRITTEN" : /DENIED/.test(ev.result || "") ? "DENIED" : /REJECTED/.test(ev.result || "") ? "BLOCKED" : "");
      break;
    }
    case "trace_guard": near(ev.step).appendChild(el("div", "notice guard", `Safety check: ${esc(ev.detail)}`)); break;
    case "trace_injection_flag": near(ev.step).appendChild(el("div", "notice security", `Planted instructions found in ${esc(ev.tool)} output. Treated as data and ignored.`)); break;
    case "trace_harness_repair": near(ev.step).appendChild(el("div", "notice repair", `Local mode fixed a ${esc(ev.repair_kind)}${ev.notes ? ": " + esc(ev.notes.join("; ")) : ""}.`)); break;
    case "trace_regression_test": near(ev.step).appendChild(el("div", "notice guard", `Regression test ${esc(ev.path)}: ${esc(ev.before)} on the original design, ${esc(ev.after)} now${ev.valid ? ". It catches the bug." : "."}`)); break;
    case "approval_request": approvalCard(ev); break;
    case "approval_given": S.wave.cache = {}; loadFiles().then(() => openFile(ev.path, { stay: true, mode: "change" })); break;
    case "question": questionCard(ev); break;
    case "trace_memory_write": t.appendChild(el("div", "notice repair", `Saved a lesson for next time: ${esc(ev.record?.note || "")}`)); break;
    case "finished": finalCard(ev); break;
    case "checks": checksRow(ev); break;
    case "failed": t.appendChild(el("div", "final bad", `<h3>The run stopped with an error</h3><p>${esc(ev.error)}</p>`)); break;
    case "stopping": t.appendChild(el("div", "notice", "Stopping after the current step…")); break;
  }
  scrollDown();
}
function diffHtml(diff) {
  return diff.split("\n").map((l) => {
    const c = l.startsWith("+++") || l.startsWith("---") || l.startsWith("@@") ? "hunk" : l.startsWith("+") ? "add" : l.startsWith("-") ? "del" : "";
    return `<div class="${c}">${esc(l) || " "}</div>`;
  }).join("");
}
function proposalFromDiff(diff) {  // the two sides of a unified diff, for the side-by-side view
  const before = [], after = [];
  for (const l of diff.split("\n")) {
    if (l.startsWith("+++") || l.startsWith("---")) continue;
    if (l.startsWith("@@")) { if (before.length) { before.push("…"); after.push("…"); } continue; }
    if (l.startsWith("-")) before.push(l.slice(1)); else if (l.startsWith("+")) after.push(l.slice(1));
    else { before.push(l.slice(1)); after.push(l.slice(1)); }
  }
  return { before: before.join("\n"), after: after.join("\n") };
}
function approvalCard(ev) {
  const card = el("div", "approval",
    `<h3>Approve this change to ${esc(ev.path)}?</h3><p class="reason">${esc(ev.reason)}</p>` +
    `<div class="diff">${diffHtml(ev.diff || "")}</div>` +
    `<div class="approval-row"><button class="btn small" data-act="sbs">Compare side by side</button></div>` +
    `<div class="approval-row"><input placeholder="Optional note to the assistant" aria-label="Note">` +
    `<button class="btn deny">Deny</button><button class="btn approve">Approve and write</button></div>`);
  card.querySelector('[data-act="sbs"]').addEventListener("click", () => {
    Object.assign(S.code, { path: ev.path, proposal: proposalFromDiff(ev.diff || ""), mode: "change", highlight: [] });
    renderCode(); showTab("code");
  });
  const send = async (ok) => {
    const note = card.querySelector("input").value;
    card.querySelectorAll("button").forEach((b) => (b.disabled = true));
    await api("/api/respond", { session: S.session, approve: ok, note }).catch((e) => alert(e.message));
    card.querySelector(".approval-row:last-child").innerHTML = `<span class="decided">${ok ? "Approved. The file was written." : "Denied. Nothing was written."}</span>`;
  };
  card.querySelector(".approve").addEventListener("click", () => send(true));
  card.querySelector(".deny").addEventListener("click", () => send(false));
  timeline().appendChild(card);
  Object.assign(S.code, { path: ev.path, proposal: proposalFromDiff(ev.diff || ""), mode: "change", highlight: [] });
  renderCode(); showTab("code");
}
function questionCard(ev) {
  const card = el("div", "question", `<h3>The assistant asks</h3><p>${esc(ev.question)}</p>` +
    `<div class="approval-row"><input placeholder="Your answer (leave empty if you don't know)" aria-label="Answer"><button class="btn primary">Send</button></div>`);
  card.querySelector("button").addEventListener("click", async () => {
    const text = card.querySelector("input").value;
    await api("/api/respond", { session: S.session, text }).catch((e) => alert(e.message));
    card.querySelector(".approval-row").innerHTML = `<span class="decided">You answered: ${esc(text || "(no more information)")}</span>`;
  });
  timeline().appendChild(card);
}
const STATUS_WORDS = { fixed: "Fixed and verified", needs_info: "Needs more information", blocked: "Could not finish",
  denied: "Stopped: you denied the change", limit: "Stopped at the step or cost limit", interrupted: "Stopped; you can resume it", error: "Stopped with an error" };
function finalCard(ev) {
  const ok = ev.status === "fixed";
  const card = el("div", `final ${ok ? "ok" : ["needs_info", "denied"].includes(ev.status) ? "" : "bad"}`,
    `<h3>${esc(STATUS_WORDS[ev.status] || ev.status)}</h3><p>${esc(ev.summary || "")}</p>` +
    `<div class="metrics"><div><b>${ev.steps}</b><span>model calls</span></div><div><b>${(ev.input_tokens + ev.output_tokens).toLocaleString()}</b><span>tokens</span></div>` +
    `<div><b>${ev.cost_usd ? "$" + ev.cost_usd.toFixed(4) : "$0"}</b><span>cost</span></div><div><b>${ev.elapsed_s}s</b><span>time</span></div></div>`);
  card.id = "finalCard";
  if (ok) {
    const acts = el("div", "final-actions");
    const b1 = el("button", "btn small", "Compare waveforms, before vs after"), b2 = el("button", "btn small", "See the code change"), b3 = el("button", "btn small", "See the proof");
    b1.addEventListener("click", () => { S.wave.mode = "compare"; S.wave.cursor = null; S.wave.cache = {}; showTab("wave"); loadWave(); });
    b2.addEventListener("click", () => { const p = S.changed[0] || S.code.path; if (p) openFile(p, { mode: "change" }); });
    b3.addEventListener("click", () => runProof("current"));
    acts.append(b1, b2, b3); card.appendChild(acts);
  }
  timeline().appendChild(card);
}
function checksRow(ev) {
  const card = $("#finalCard") || timeline();
  const fixed = $("#finalCard")?.classList.contains("ok");
  const row = el("div", "checks", `<span class="lead">${fixed ? "Independent checks the assistant never saw" : "Independent checks on the design as it is now"}</span>` +
    (ev.hidden_test ? `<span class="check">Hidden randomized test ${pill(ev.hidden_test)}</span>` : "") +
    (ev.formal ? `<span class="check">Formal re-check ${pill(ev.formal)}</span>` : ""));
  card.insertBefore(row, card.querySelector(".final-actions"));
}

// ------------------------------------------------------------------ past runs (read-only replay of the record)
async function loadHistory() {
  try {
    const { runs } = await api("/api/history");
    const ul = $("#historyList"); ul.innerHTML = runs.length ? "" : `<li class="empty">No runs yet.</li>`;
    for (const r of runs.slice(0, 10)) {
      const li = el("li", "", `<span class="h-status">${esc(r.status)}</span>${esc(r.request.length > 60 ? r.request.slice(0, 58) + "…" : r.request)}`);
      li.title = `${r.run_id}\n${r.workspace}`;
      li.addEventListener("click", () => showPastRun(r));
      ul.appendChild(li);
    }
  } catch { /* history is optional */ }
}
async function showPastRun(r) {
  const { events } = await api(`/api/trace?run=${enc(r.run_id)}`);
  $("#welcome")?.remove(); timeline().innerHTML = ""; S.steps = {}; S.lastTool = {};
  timeline().appendChild(el("div", "run-head", `<span class="pill">Past run</span><span class="mono">${esc(r.run_id)}</span>`));
  for (const e of events) {
    const k = e.event;
    if (["model_call", "tool_call", "guard", "injection_flag", "harness_repair", "regression_test"].includes(k)) handle({ ...e, kind: "trace_" + k, repair_kind: e.kind });
    else if (k === "approval") timeline().appendChild(el("div", "notice", `You ${esc(e.decision)} a change to ${esc(e.path)}.`));
    else if (k === "finish") timeline().appendChild(el("div", `final ${e.status === "fixed" ? "ok" : ""}`, `<h3>${esc(STATUS_WORDS[e.status] || e.status)}</h3><p>${esc(e.summary || "")}</p>`));
  }
  for (const e of events.filter((x) => x.event === "tool_call" && x.ok)) {
    const slot = S.lastTool[`${e.step}:${e.name}`];
    if (slot) { const m = /"result": "([A-Z_]+)"/.exec(e.result || ""); if (m) slot.row.querySelector(".res").innerHTML = pill(m[1]); slot.det.textContent = e.result || ""; }
  }
}

// ------------------------------------------------------------------ settings and memory
$("#settingsBtn").addEventListener("click", () => $("#settingsDlg").showModal());
$("#saveSettings").addEventListener("click", async (e) => {
  e.preventDefault();
  const body = {};
  const map = { OPENAI_API_KEY: "#openaiKey", ANTHROPIC_API_KEY: "#anthropicKey", NVIDIA_API_KEY: "#nvidiaKey", CUSTOM_BASE_URL: "#customUrl", CUSTOM_API_KEY: "#customKey" };
  for (const [k, sel] of Object.entries(map)) { const v = $(sel).value.trim(); if (v) body[k] = v; $(sel).value = ""; }
  await api("/api/settings", body).catch((err) => alert(err.message));
  await loadInfo(); $("#settingsDlg").close();
});
async function showMemory() {
  const { notes } = await api("/api/memory");
  const ul = $("#memoryList"); ul.innerHTML = notes.length ? "" : `<li class="muted">Nothing saved yet.</li>`;
  for (const n of notes) {
    const li = el("li", "", `<span>${esc(n.note)}</span><button class="btn small deny">Delete</button>`);
    li.querySelector("button").addEventListener("click", async (e) => { e.preventDefault(); await api("/api/memory", { action: "delete", id: n.id }); showMemory(); });
    ul.appendChild(li);
  }
}
$("#memoryBtn").addEventListener("click", async () => { await showMemory(); $("#memoryDlg").showModal(); });
$("#memClear").addEventListener("click", async (e) => { e.preventDefault(); if (confirm("Forget every saved lesson?")) { await api("/api/memory", { action: "clear" }); showMemory(); } });

// ------------------------------------------------------------------ start
(async function init() {
  try { await Promise.all([loadInfo(), loadCases(), loadHistory()]); }
  catch (err) { toast(`Could not reach the local server: ${err.message}`, "security"); }
})();
