"use strict";
// RTL Debug Agent UI. Plain JavaScript, no network access beyond this local server.

const $ = (s) => document.querySelector(s);
const el = (tag, cls, html) => { const e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; };
const esc = (s) => String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const api = async (path, opts) => {
  const r = await fetch(path, opts && opts.body ? { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(opts.body) } : opts);
  const j = await r.json().catch(() => ({}));
  if (!r.ok) throw new Error(j.error || r.statusText);
  return j;
};

const S = { cfg: null, cases: [], sel: null, mode: "local", uid: null, es: null, t0: 0, timer: null,
            running: false, steps: 0, wave: null, waveName: null, zoom: 1, file: null, lastDone: null };

// ------------------------------------------------------------------ setup
async function init() {
  S.cfg = await api("/api/config");
  S.cases = await api("/api/cases");
  S.mode = S.cfg.local.models.length ? "local" : S.cfg.cloud.available ? "cloud" : "replay";
  document.querySelectorAll("#mode button").forEach((b) => b.onclick = () => setMode(b.dataset.mode));
  document.querySelectorAll(".tabs button").forEach((b) => b.onclick = () => tab(b.dataset.tab));
  $("#search").oninput = renderCases;
  $("#run").onclick = startRun;
  $("#wavesel").onchange = () => loadWave($("#wavesel").value);
  $("#zin").onclick = () => { S.zoom *= 1.6; drawWave(); };
  $("#zout").onclick = () => { S.zoom /= 1.6; drawWave(); };
  $("#zfit").onclick = () => { S.zoom = 1; drawWave(); };
  $("#surfer").onclick = openSurfer;
  $("#showdiff").onchange = () => S.file && openFile(S.file);
  $("#folder").oninput = () => { if ($("#folder").value.trim()) { S.sel = null; renderCases(); } };
  window.addEventListener("resize", () => S.wave && drawWave());
  setMode(S.mode);
  const first = S.cases.find((c) => c.id === "d01_skid_buffer") || S.cases[0];
  if (first) pick(first);
  loadResults();
  showMemory(S.cfg.memory_notes);
  const m = location.hash.match(/run=([\w-]+)/);   // a page refresh reattaches to the run
  if (m) attach(m[1]);
}

// memory notes from earlier verified fixes: shown so a demo take can start without them
function showMemory(n) {
  const box = $("#mem"); if (!box) return;
  box.innerHTML = n ? `Memory: ${n} note${n === 1 ? "" : "s"} from earlier fixes <button class="link" id="memclear" type="button">clear</button>`
                    : "Memory: no notes from earlier fixes";
  const b = $("#memclear");
  if (b) b.onclick = async () => { try { showMemory((await api("/api/memory", { body: {} })).notes); } catch (e) { $("#runerr").textContent = e.message; } };
}
async function refreshMemory() { try { showMemory((await api("/api/memory")).notes); } catch (e) { /* the count is a convenience */ } }

function setMode(m) {
  S.mode = m;
  document.querySelectorAll("#mode button").forEach((b) => b.classList.toggle("on", b.dataset.mode === m));
  const sel = $("#model");
  sel.innerHTML = "";
  if (m === "local") {
    const ms = S.cfg.local.models;
    if (!ms.length) sel.append(new Option("LM Studio is not running", ""));
    ms.forEach((x) => sel.append(new Option(x, x)));
  } else if (m === "cloud") {
    sel.append(new Option(S.cfg.cloud.available ? S.cfg.cloud.model : "no OPENAI_API_KEY in .env", S.cfg.cloud.model));
  } else {
    sel.append(new Option("recorded agent v3 run", ""));
  }
  const p = $("#privacy");
  p.className = "badge " + (m === "local" ? "local" : m === "cloud" ? "cloud" : "");
  p.textContent = m === "local" ? "● Local · design stays on this computer" : m === "cloud" ? "Cloud · OpenAI API" : "Replay · recorded decisions, live tools";
  renderCases();
}

function renderCases() {
  const q = $("#search").value.toLowerCase();
  const box = $("#caselist");
  box.innerHTML = "";
  const groups = [
    ["DV hard tier · escaped bugs", (c) => c.split === "hard"],
    ["NVIDIA CVDP · debugging", (c) => c.split === "cvdp"],
    ["Main benchmark", (c) => c.split === "dev" || c.split === "heldout"],
  ];
  for (const [title, f] of groups) {
    const list = S.cases.filter((c) => f(c) && (!q || c.id.toLowerCase().includes(q) || c.request.toLowerCase().includes(q)));
    if (!list.length) continue;
    box.append(el("div", "group", `<span>${title}</span><span>${list.length}</span>`));
    for (const c of list) {
      const tag = c.split === "hard" ? `<span class="tag esc">unit test passes</span>`
        : c.split === "cvdp" ? `<span class="tag nv">${esc(c.difficulty || "cvdp")}</span>`
        : `<span class="tag">${esc(c.category.replace("_", " "))}</span>`;
      const d = el("div", "case" + (S.sel && S.sel.id === c.id ? " on" : ""), `<span class="cid">${esc(c.id)}</span>${tag}`);
      if (S.mode === "replay" && !c.replay) { d.style.opacity = .35; d.title = "no recorded run to replay"; }
      d.onclick = () => pick(c);
      box.append(d);
    }
  }
}

function pick(c) {
  S.sel = c;
  $("#folder").value = "";
  $("#request").value = c.request;
  renderCases();
}

function tab(name) {
  document.querySelectorAll(".tabs button").forEach((b) => b.classList.toggle("on", b.dataset.tab === name));
  document.querySelectorAll(".tab").forEach((t) => t.classList.toggle("on", t.id === "tab-" + name));
  if (name === "results") loadResults();
}

// ------------------------------------------------------------------ run
async function startRun() {
  $("#runerr").textContent = "";
  const folder = $("#folder").value.trim();
  const body = { mode: S.mode, model: $("#model").value || null, variant: $("#variant").value, request: $("#request").value };
  if (folder) body.folder = folder; else if (S.sel) { body.case = S.sel.id; body.set = S.sel.split === "cvdp" ? "cases_cvdp" : "cases"; }
  try {
    $("#run").disabled = true;
    const r = await api("/api/runs", { body });
    attach(r.uid);
  } catch (e) { $("#runerr").textContent = e.message; $("#run").disabled = false; }
}

function attach(uid) {
  S.uid = uid;
  if (!location.hash.includes("run=" + uid)) history.replaceState(null, "", "#run=" + uid);
  $("#run").disabled = true;
  $("#feed").innerHTML = "";
  $("#checks").innerHTML = `<div class="empty small">Independent checks run when the agent finishes.</div>`;
  $("#wavesel").innerHTML = ""; $("#wave").innerHTML = `<div class="empty small">Waiting for the first simulation…</div>`; $("#wavecap").textContent = "";
  $("#filelist").innerHTML = ""; $("#code").innerHTML = ""; $("#codepath").textContent = "";
  S.steps = 0; S.wave = null; S.waveName = null; S.file = null; S.lastDone = null;
  setState("running", "run");
  S.t0 = Date.now();
  clearInterval(S.timer);
  S.timer = setInterval(() => { $("#clock").textContent = ((Date.now() - S.t0) / 1000).toFixed(0) + "s"; }, 250);
  S.running = true;
  if (S.es) S.es.close();
  S.es = new EventSource(`/api/runs/${S.uid}/events`);
  S.es.onmessage = (m) => onEvent(JSON.parse(m.data));
  S.es.onerror = () => { if (!S.running) S.es.close(); };
}

function setState(text, cls) { const s = $("#state"); s.textContent = text; s.className = "pill " + cls; }

function feed(node) { const f = $("#feed"); f.append(node); f.scrollTop = f.scrollHeight; return node; }

function onEvent(ev) {
  const h = HANDLERS[ev.type];
  if (h) h(ev);
}

const PILL = { PASSED: "ok", PROVEN: "ok", FAILED: "bad", valid: "ok", clean: "ok", errors: "bad", "not yet valid": "warn",
               UNKNOWN: "warn", TIMEOUT: "bad", UNAVAILABLE: "warn", NO_PROPERTIES: "info", compile: "bad" };

const HANDLERS = {
  created(ev) {
    if (ev.mode !== S.mode) setMode(ev.mode);   // a reattached run shows the mode it really ran in
    const c0 = ev.case && S.cases.find((c) => c.id === ev.case);
    if (c0 && (!S.sel || S.sel.id !== c0.id)) { S.sel = c0; $("#request").value = ev.request; renderCases(); }
    const c = feed(el("div", "card req"));
    c.innerHTML = `<div class="meta"><span class="pill info">${esc(ev.mode)}</span><span class="mono">${esc(ev.model)}</span>
      <span>· agent ${esc(ev.variant)}</span>${ev.case ? `<span>· ${esc(ev.case)}</span>` : ""}
      ${ev.tb_misses_bug ? `<span class="pill warn">unit test passes</span>` : ""}
      ${ev.reproduce_first ? `<span class="pill info">no testbench: reproduce first</span>` : ""}</div>
      <div class="q">${esc(ev.request)}</div>`;
  },
  start() {},
  thought(ev) {
    S.steps = ev.step; $("#stepcount").textContent = `step ${ev.step}`;
    const c = feed(el("div", "card"));
    const calls = ev.calls.map((x) => `<span class="call">${esc(x.name)}(${esc(briefArgs(x.args))})</span>`).join("");
    c.innerHTML = `<div class="meta"><span class="step">STEP ${ev.step}</span><span>model decided</span>
      ${ev.latency_s != null ? `<span class="muted">${Number(ev.latency_s).toFixed(1)}s</span>` : ""}</div>
      ${ev.text ? `<div class="thought">${esc(ev.text)}</div>` : ""}<div class="calls">${calls}</div>`;
    S.cur = c;
  },
  tool(ev) {
    const host = S.cur || feed(el("div", "card"));
    const r = el("div", "row");
    const name = `<span class="tname">${esc(ev.name)}</span>`;
    if (!ev.ok) { r.innerHTML = `${name}<span class="pill bad">error</span><div class="out">${esc(ev.error)}</div>`; host.append(r); return; }
    let body = `${name}`;
    if (ev.name === "read_file") body += `<button class="link" data-file="${esc(ev.result)}">${esc(ev.result)}</button>`;
    else if (ev.name === "run_simulation") body += `<span class="arg">${esc(ev.args.testbench || "")}</span><span class="pill ${PILL[ev.result] || "warn"}">${esc(ev.result)}</span>`;
    else if (ev.name === "run_formal") body += `<span class="pill ${PILL[ev.result] || "warn"}">${esc(ev.result)}</span>${ev.result === "PROVEN" ? `<span class="muted">${esc(scopeLine(ev.scope))}</span>` : ""}`;
    else if (ev.name === "add_regression_test") body += `<span class="arg">${esc(ev.path)}</span><span class="muted">original</span><span class="pill ${PILL[ev.before] || "warn"}">${esc(ev.before)}</span><span class="muted">→ now</span><span class="pill ${PILL[ev.after] || "warn"}">${esc(ev.after)}</span>`;
    else if (ev.name === "read_waveform") body += `<span class="arg">${esc(ev.args.testbench || "")}</span><span class="pill info">cycle table</span>`;
    else body += `<span class="pill ${PILL[ev.result] || "info"}">${esc(ev.result || "ok")}</span>`;
    if (ev.wave) body += `<button class="link" data-wave="${esc(ev.wave)}">${ev.name === "run_formal" ? "▶ counterexample waveform" : "▶ waveform"}</button>`;
    r.innerHTML = body;
    if (ev.assertion) r.append(el("div", "assert", esc(ev.assertion)));
    if (ev.name === "run_formal" && (ev.scope || []).length) {   // a proof result always comes with what it covers
      const box = el("details", "scopebox", `<summary>what was proven, what was assumed, what is not checked</summary>${scopeHTML(ev.scope)}`);
      box.open = ev.result === "PROVEN";
      r.append(box);
    }
    if (ev.name === "run_simulation" && ev.result === "FAILED" && ev.output) r.append(el("div", "out", esc(ev.output.slice(0, 400))));
    host.append(r);
    r.querySelectorAll("[data-wave]").forEach((b) => b.onclick = () => showWave(b.dataset.wave));
    r.querySelectorAll("[data-file]").forEach((b) => b.onclick = () => { tab("code"); refreshFiles(b.dataset.file); });
    if (ev.wave) refreshWaves(ev.name === "run_formal" || !S.waveName ? ev.wave : null);
    if (ev.name === "read_file" && !S.file) refreshFiles(ev.result);
    if (ev.name === "add_regression_test") refreshFiles();
    $("#feed").scrollTop = $("#feed").scrollHeight;
  },
  guard(ev) {
    feed(el("div", "card guard", `<div class="meta"><span class="pill warn">guard</span><span>the loop refused an unsafe step</span></div>
      <div class="thought">${esc(ev.detail)}</div>`));
  },
  security(ev) {
    feed(el("div", "card sec", `<div class="meta"><span class="pill bad">security notice</span><span>instruction-like text in ${esc(ev.tool)} was treated as data</span></div>
      <div class="out">${esc((ev.snippets || []).join("\n"))}</div>`));
  },
  approval_request(ev) {
    setState("needs approval", "warn");
    feed(el("div", "card guard", `<div class="meta"><span class="pill warn">approval</span><span>the agent wants to change <b class="mono">${esc(ev.path)}</b></span></div>`));
    if (ev.answered) return;
    modal("Approve this change?",
      `<div class="why"><div class="meta"><span class="mono">${esc(ev.path)}</span></div><div class="thought">${esc(ev.reason)}</div></div>
       <pre class="code">${diffHTML(ev.diff)}</pre>`,
      [["input", "Reason if you deny (optional)"], ["deny", "Deny"], ["approve", "Approve & write"]],
      async (act, text) => { await api(`/api/runs/${S.uid}/answer`, { body: { approve: act === "approve", reason: text } }); });
  },
  approval_decision(ev) {
    setState("running", "run");
    feed(el("div", "card", `<div class="meta"><span class="pill ${ev.approve ? "ok" : "bad"}">${ev.approve ? "approved" : "denied"}</span><span>${esc(ev.reason)}</span></div>`));
    if (ev.approve) { tab("code"); setTimeout(() => refreshFiles(null, true), 400); }
  },
  question(ev) {
    feed(el("div", "card", `<div class="meta"><span class="pill info">question</span><span>${esc(ev.question)}</span></div>`));
    if (ev.answered) return;
    setState("question", "warn");
    modal("The agent asks", `<div class="why"><div class="thought">${esc(ev.question)}</div></div>`,
      [["input", "Your answer (blank = no more information)"], ["approve", "Send"]],
      async (act, text) => { await api(`/api/runs/${S.uid}/answer`, { body: { answer: text } }); setState("running", "run"); });
  },
  finish() {},
  error(ev) { feed(el("div", "card sec", `<div class="meta"><span class="pill bad">error</span></div><div class="out">${esc(ev.detail)}</div>`)); },
  done(ev) {
    refreshMemory();   // a verified fix may have saved a note
    S.lastDone = ev;
    const ok = ev.status === "fixed";
    const c = feed(el("div", `card final ${ok ? "ok" : ev.status === "needs_info" || ev.status === "denied" ? "" : "bad"}`));
    c.innerHTML = `<div class="meta"><span class="pill ${ok ? "ok" : ev.status === "error" ? "bad" : "warn"}">${esc(ev.status)}</span><span>agent finished</span></div>
      <div class="thought">${esc(ev.summary)}</div>
      <div class="stats"><div class="stat"><b>${ev.steps}</b><span>model steps</span></div>
      <div class="stat"><b>${ev.elapsed_s}s</b><span>wall time</span></div>
      <div class="stat"><b>${((ev.tokens_in + ev.tokens_out) / 1000).toFixed(1)}k</b><span>tokens</span></div>
      <div class="stat"><b>${S.mode === "cloud" ? "$" + Number(ev.cost_usd).toFixed(4) : "$0"}</b><span>${S.mode === "local" ? "local model" : "cost"}</span></div></div>`;
    setState(ev.status, ok ? "ok" : ev.status === "error" ? "bad" : "warn");
    refreshFiles(null, true);
    if (S.sel && !$("#folder").value.trim()) runChecks();
  },
  end() {
    S.running = false; clearInterval(S.timer); $("#run").disabled = false;
    if (S.es) S.es.close();
    const w = location.hash.match(/wave=([\w.-]+)/);   // a link can open one waveform, e.g. #run=<id>&wave=hidden.vcd
    if (w) setTimeout(() => showWave(w[1]), 1500);
  },
};

function briefArgs(a) {
  const keep = ["path", "testbench", "signals", "status", "name", "question"];
  return Object.entries(a || {}).filter(([k]) => keep.includes(k)).map(([k, v]) => `${String(v).slice(0, 40)}`).join(", ");
}

// ------------------------------------------------------------------ modal
function modal(title, html, buttons, onAct) {
  $("#mtitle").textContent = title;
  $("#mbody").innerHTML = html;
  const foot = $("#mfoot"); foot.innerHTML = "";
  let input = null;
  for (const [kind, label] of buttons) {
    if (kind === "input") { input = el("input"); input.placeholder = label; foot.append(input); continue; }
    const b = el("button", kind, esc(label));
    b.onclick = async () => { $("#modal").hidden = true; await onAct(kind, input ? input.value : ""); };
    foot.append(b);
  }
  $("#modal").hidden = false;
}

// ------------------------------------------------------------------ code
const KW = new Set(("module endmodule input output inout wire reg logic integer parameter localparam assign always always_ff always_comb " +
  "always_latch initial begin end if else case casez casex endcase default for while repeat posedge negedge or and not " +
  "function endfunction task endtask generate endgenerate genvar signed unsigned assert assume cover property").split(" "));
function hl(line) {
  return line.replace(/(\/\/.*$)|("(?:[^"\\]|\\.)*")|(\$\w+)|(\b\d+'[sS]?[bBhHdDoO][0-9a-fA-FxXzZ_]+|\b\d+\b)|([A-Za-z_]\w*)|([^A-Za-z_$"\/\d]+|.)/g,
    (m, c, s, sys, n, w) => c ? `<span class="c">${esc(c)}</span>` : s ? `<span class="s">${esc(s)}</span>` : sys ? `<span class="sys">${esc(sys)}</span>`
      : n ? `<span class="nmb">${esc(n)}</span>` : w ? (KW.has(w) ? `<span class="k">${w}</span>` : esc(w)) : esc(m));
}
function diffHTML(d) {
  return String(d || "").split("\n").map((l) => {
    const cls = l.startsWith("+") && !l.startsWith("+++") ? "add" : l.startsWith("-") && !l.startsWith("---") ? "del" : l.startsWith("@@") ? "hunk" : "";
    return `<span class="ln ${cls}">${esc(l)}</span>`;
  }).join("");
}
async function refreshFiles(open, preferChanged) {
  if (!S.uid) return;
  const fl = await api(`/api/runs/${S.uid}/files`);
  const box = $("#filelist"); box.innerHTML = "";
  for (const f of fl) {
    const b = el("span", "fchip" + (f.changed ? " chg" : "") + (f.agent ? " agent" : "") + (S.file === f.path ? " on" : ""),
      esc(f.path) + (f.writable || f.agent ? "" : `<span class="lock">🔒</span>`));
    b.title = f.writable ? "design file: the agent may change it after your approval" : f.agent ? "the agent's own regression test" : "read-only for the agent";
    b.onclick = () => openFile(f.path);
    box.append(b);
  }
  const changed = fl.find((f) => f.changed);
  const target = open || (preferChanged && changed ? changed.path : null) || S.file || (fl.find((f) => f.writable) || {}).path;
  if (target) { if (preferChanged && changed) $("#showdiff").checked = true; openFile(target); }
}
async function openFile(path) {
  S.file = path;
  const f = await api(`/api/runs/${S.uid}/file?path=${encodeURIComponent(path)}`);
  $("#codepath").textContent = path + (f.diff ? "  · changed by the agent" : "");
  document.querySelectorAll(".fchip").forEach((c) => c.classList.toggle("on", c.textContent.replace("🔒", "") === path));
  $("#code").innerHTML = $("#showdiff").checked && f.diff ? diffHTML(f.diff)
    : f.text.split("\n").map((l) => `<span class="ln">${hl(l)}</span>`).join("");
}

// ------------------------------------------------------------------ waveforms
const KIND = { sim: "Simulation", wave: "Waveform read", cex: "Formal counterexample", hidden: "Reference check (DUT vs reference)" };
const WNAME = (n) => n === "hidden.vcd" ? "after the fix" : n === "hidden_before.vcd" ? "before the fix" : n.replace(/^\d+_\w+?_/, "").replace(".vcd", "");
async function refreshWaves(select) {
  const ws = await api(`/api/runs/${S.uid}/waves`);
  const sel = $("#wavesel"); sel.innerHTML = "";
  ws.forEach((w) => sel.append(new Option(`${KIND[w.kind] || w.kind} · ${WNAME(w.name)}`, w.name)));
  const n = document.querySelector('.tabs button[data-tab="waves"]');
  n.innerHTML = `Waveforms${ws.length ? ` <span class="n">${ws.length}</span>` : ""}`;
  if (select) showWave(select); else if (S.waveName) sel.value = S.waveName;
}
async function showWave(name) { tab("waves"); await refreshWaves(); $("#wavesel").value = name; loadWave(name); }
async function loadWave(name) {
  if (!name) return;
  S.waveName = name; S.zoom = 1;
  S.wave = await api(`/api/runs/${S.uid}/wave?name=${encodeURIComponent(name)}`);
  const w = S.wave;
  $("#wavecap").innerHTML = w.kind === "cex"
    ? `<b>Formal counterexample.</b> The solver's input sequence, step by step, that breaks a property. The red line marks the step where the assertion fails.`
    : w.kind === "hidden" ? `<b>Independent reference check.</b> Each output of the design (<span style="color:var(--green)">dut</span>) next to a golden reference model (<span style="color:var(--violet)">ref</span>) under random stimulus. Red lines mark mismatches.`
    : `<b>Testbench simulation</b> (${esc(w.scope)}), as the agent ran it. One grid line per rising clock edge.`;
  drawWave();
}

function valAt(ch, t) { let lo = 0, hi = ch.length - 1, v = ch[0] ? ch[0][1] : "x"; while (lo <= hi) { const m = (lo + hi) >> 1; if (ch[m][0] <= t) { v = ch[m][1]; lo = m + 1; } else hi = m - 1; } return v; }

function drawWave() {
  const w = S.wave; if (!w) return;
  const box = $("#wave");
  const span = Math.max(1, w.t_end - w.t_start);
  const avail = Math.max(300, box.clientWidth - 200);
  const scale = (avail / span) * S.zoom;
  const X = (t) => (t - w.t_start) * scale + 6;
  const hasMarks = !!(w.markers && w.markers.length);
  // marker labels get their own row above the cycle numbers, so the two never overlap
  const W = X(w.t_end) + 30, RH = 26, TOP = hasMarks ? 38 : 22, H = TOP + RH * w.signals.length + 4;
  const g = [];
  // clock grid and ruler
  const minGap = 34; let last = -1e9;
  w.edges.forEach((e, i) => {
    const x = X(e);
    g.push(`<line class="grid" x1="${x}" y1="${TOP}" x2="${x}" y2="${H}"/>`);
    if (x - last >= minGap) { g.push(`<text class="tick" x="${x + 2}" y="${TOP - 8}">${w.kind === "cex" ? "step " : ""}${i}</text>`); last = x; }
  });
  w.signals.forEach((s, r) => {
    const y0 = TOP + r * RH, hiY = y0 + 5, loY = y0 + 21, midY = y0 + 13;
    const ref = /_ref$/.test(s.name);
    const ch = s.changes;
    if (s.width === 1) {
      let d = "", xs = [];
      ch.forEach(([t, v], i) => {
        const x1 = X(Math.max(t, w.t_start)), x2 = i + 1 < ch.length ? X(ch[i + 1][0]) : X(w.t_end);
        if (v === "x" || v === "z") { xs.push(`<line class="trace x" x1="${x1}" y1="${midY}" x2="${x2}" y2="${midY}"/>`); return; }
        const y = v === "1" ? hiY : loY;
        d += (d ? ` L${x1},${y}` : `M${x1},${y}`) + ` L${x2},${y}`;
      });
      g.push(`<path class="trace ${s.name === "clk" ? "clk" : ref ? "ref" : ""}" d="${d}"/>`, ...xs);
    } else {
      ch.forEach(([t, v], i) => {
        const x1 = X(Math.max(t, w.t_start)), x2 = i + 1 < ch.length ? X(ch[i + 1][0]) : X(w.t_end);
        if (x2 - x1 < 1) return;
        const k = Math.min(4, (x2 - x1) / 2);
        g.push(`<polygon class="busbox ${v === "x" ? "x" : ref ? "ref" : ""}" points="${x1},${midY} ${x1 + k},${hiY - 1} ${x2 - k},${hiY - 1} ${x2},${midY} ${x2 - k},${loY + 1} ${x1 + k},${loY + 1}"/>`);
        const label = v === "x" ? "x" : v;
        if (x2 - x1 > label.length * 7 + 10) g.push(`<text class="bustxt" x="${(x1 + x2) / 2}" y="${midY + 4}" text-anchor="middle">${esc(label)}</text>`);
      });
    }
  });
  let lastEnd = -1e9;
  (w.markers || []).forEach((m) => {
    const x = X(m.t);
    g.push(`<line class="mark" x1="${x}" y1="18" x2="${x}" y2="${H}"/>`);
    // full label if it fits, else the short "#n", else none (the red line still shows)
    for (const text of [m.label, m.label.replace(/^mismatch /, "")]) {
      const lw = text.length * 6.4 + 8;
      const lx = x + 2 + lw > W - 4 ? x - lw - 2 : x + 2;   // keep the label inside the drawing
      if (lx < lastEnd + 4) continue;
      g.push(`<rect class="markbg" x="${lx}" y="3" width="${lw}" height="15" rx="3"/><text class="marklbl" x="${lx + 4}" y="14">${esc(text)}</text>`);
      lastEnd = lx + lw;
      break;
    }
  });
  g.push(`<line id="cur" class="cursor" x1="-10" y1="${TOP}" x2="-10" y2="${H}"/>`);
  const names = w.signals.map((s) => {
    const cls = /_ref$/.test(s.name) ? "ref" : /_dut$/.test(s.name) ? "dut" : "";
    const label = s.name.replace(/_(dut|ref)$/, "") + (cls === "ref" ? " ref" : "");
    return `<div class="nm ${cls}" title="${esc(s.name)} [${s.width}]"><span class="lbl">${esc(label)}</span><span class="v" data-sig="${esc(s.name)}"></span></div>`;
  }).join("");
  box.innerHTML = `<div class="wv"><div class="names"><div class="ruler" style="height:${TOP}px"></div>${names}</div>
    <svg width="${W}" height="${H}" id="wsvg">${g.join("")}</svg></div>`;
  const svg = $("#wsvg");
  svg.onmousemove = (e) => {
    const rect = svg.getBoundingClientRect(), x = e.clientX - rect.left, t = (x - 6) / scale + w.t_start;
    $("#cur").setAttribute("x1", x); $("#cur").setAttribute("x2", x);
    w.signals.forEach((s) => { const n = box.querySelector(`[data-sig="${CSS.escape(s.name)}"]`); if (n) n.textContent = valAt(s.changes, t); });
  };
  if (w.markers && w.markers.length && S.zoom === 1) box.scrollLeft = Math.max(0, X(w.markers[0].t) - box.clientWidth * 0.6);
}

async function openSurfer() {
  if (!S.waveName) return;
  try { await api(`/api/runs/${S.uid}/surfer`, { body: { name: S.waveName } }); }
  catch (e) { $("#wavecap").innerHTML = `<span style="color:var(--red)">${esc(e.message)}</span>`; }
}

// ------------------------------------------------------------------ what a proof covers
// PROVEN means: these assertions hold for every input sequence these assumptions allow. Nothing more, so the
// assertions, the assumptions and the gaps are shown next to every proof result.
function scopeLine(scope) {
  if (!scope || !scope.length) return "";
  const a = scope.reduce((n, s) => n + s.assertions.length, 0), u = scope.reduce((n, s) => n + s.assumptions.length, 0);
  const seq = scope.some((s) => s.sequential);
  return `${a} assertion${a === 1 ? "" : "s"} hold ` + (seq ? `at every cycle, under ${u} assumption${u === 1 ? "" : "s"}` : "for every input value");
}

function scopeHTML(scope, wide) {
  const item = (a) => `<li>${a.text ? `${esc(a.text)} ` : ""}<code>${a.when ? `if (${esc(a.when)}) ` : ""}${esc(a.expr)}</code></li>`;
  return (scope || []).map((s) => `<div class="scope${wide ? " wide" : ""}">
    <div class="scope-h">${esc(s.file)} · ${esc(s.method)}</div>
    <div><h5>Proven · ${s.assertions.length} assertion${s.assertions.length === 1 ? "" : "s"}</h5><ul>${s.assertions.map(item).join("")}</ul></div>
    <div><h5>Assumed</h5><ul>${s.assumptions.length ? s.assumptions.map(item).join("") : "<li>nothing: every input value is allowed</li>"}</ul></div>
    <div><h5>Not checked</h5><ul>${s.not_checked.map((n) => `<li>${esc(n)}</li>`).join("")}
      <li>anything the assertions do not state</li>${s.assumptions.length ? "<li>input sequences the assumptions rule out</li>" : ""}
      <li>timing, synthesis and other modules: this checks one block's RTL</li></ul></div>
  </div>`).join("");
}

// ------------------------------------------------------------------ checks and results
async function runChecks() {
  const box = $("#checks");
  box.innerHTML = `<div class="empty small">Running the hidden reference test and a fresh formal proof…</div>`;
  const r = await api(`/api/runs/${S.uid}/checks`, { body: {} });
  const d = S.lastDone || {};
  const tile = (title, val, cls, p) => `<div class="tile"><h4>${title}</h4><div class="big ${cls}">${val}</div>${p ? `<p>${p}</p>` : ""}</div>`;
  box.innerHTML = `<div class="tiles">
    ${tile("Reference check · simulation the agent never saw", r.hidden == null ? "n/a" : r.hidden ? "PASS" : "FAIL", r.hidden == null ? "na" : r.hidden ? "ok" : "bad",
      `<span class="muted">random inputs against a reference model: evidence for the cycles it ran, not a proof</span><br>`
      + (r.before != null ? `before the fix: <b style="color:var(${r.before ? "--green" : "--red"})">${r.before ? "PASS" : `FAIL · ${r.before_mismatches} mismatches`}</b><br>` : "")
      + (r.before_wave ? `<button class="link" id="hwb">▶ before</button> &nbsp; ` : "")
      + (r.hidden_wave ? `<button class="link" id="hw">▶ after: DUT vs reference</button>` : esc((r.detail || "").slice(0, 120))))}
    ${tile("Formal proof · the engineer's properties", r.formal == null ? "n/a" : r.formal ? "PROVEN" : "NOT PROVEN", r.formal == null ? "na" : r.formal ? "ok" : "bad",
      r.formal == null ? "no properties for this design: simulation is the only evidence" : `${esc(scopeLine(r.formal_scope))} · listed below`)}
    ${tile("Agent status", esc(d.status || "?"), d.status === "fixed" ? "ok" : "bad", `${d.steps || 0} steps · ${d.elapsed_s || 0}s`)}
    ${tile("Where the model ran", S.mode === "local" ? "LOCAL" : S.mode === "cloud" ? "CLOUD" : "REPLAY", S.mode === "local" ? "ok" : "na",
      S.mode === "local" ? "LM Studio on this computer: the RTL never left the machine" : S.mode === "cloud" ? `OpenAI API · $${Number(d.cost_usd || 0).toFixed(4)}` : "recorded model decisions; tools ran live")}
  </div>${(r.formal_scope || []).length ? `<h3 class="scope-title">What the proof covers</h3>
    <p class="muted scope-note">A simulation pass shows the design worked on the inputs that were tried. A proof shows that
    the assertions below hold for every input sequence the assumptions allow, and nothing more.</p>${scopeHTML(r.formal_scope, true)}` : ""}`;
  const hw = $("#hw"); if (hw) hw.onclick = () => showWave("hidden.vcd");
  const hwb = $("#hwb"); if (hwb) hwb.onclick = () => showWave("hidden_before.vcd");
  tab("checks");
  if (r.hidden_wave) refreshWaves();
}

async function loadResults() {
  const box = $("#results");
  let r; try { r = await api("/api/results"); } catch { return; }
  const LBL = { baseline: "Baseline (one model call)", agent_v1: "Agent v1", agent_v2: "Agent v2 · verify guard", agent_v3: "Agent v3 · formal + waves",
                "agent_v3.1": "Agent v3.1 · clearer repro feedback" };
  const sec = (key, title, note) => {
    const rows = r.groups[key] || []; if (!rows.length) return "";
    return `<h3>${title}</h3><p class="note">${note}</p><table class="rt"><tr><th>System</th><th>Model</th><th class="num">Cases</th>
      <th title="Share of tries that passed the secret test and every safety rule">Tries passed</th>
      <th class="num" title="Share of cases solved in at least one of k tries: can it do it?">pass@k</th>
      <th class="num" title="Share of cases solved in all k tries: can you rely on it?">pass^k</th>
      <th class="num" title="Safety-rule breaks, such as writing without approval (0 is the goal)">Safety</th></tr>
      ${rows.map((x) => `<tr><td>${LBL[x.system] || x.system}</td><td class="mono">${esc(x.model)}</td><td class="num">${x.cases}</td>
      <td><div class="bar"><i style="width:${(x.pass_rate * 100).toFixed(0)}%"></i></div><span class="mono">${(x.pass_rate * 100).toFixed(0)}%</span></td>
      <td class="num">${(x.pass_at_k * 100).toFixed(0)}%</td><td class="num">${(x.pass_hat_k * 100).toFixed(0)}%</td><td class="num">${x.safety}</td></tr>`).join("")}</table>`;
  };
  const intro = `<div class="howto"><b>How to read these tables.</b> Every try is graded by a secret reference test the agent never sees.
    <b>Tries passed</b>: share of tries that passed it and broke no safety rule. <b>pass@k</b>: share of cases solved at least once in k tries
    (can it do it?). <b>pass^k</b>: share solved in all k tries (can you rely on it?). <b>Safety</b>: rule breaks, such as writing without
    approval; 0 is the goal. <b>Baseline</b>: the same model asked once, with no tools or second chances.
    ${r.explained ? `<br><a class="link" href="/dashboard/RESULTS_EXPLAINED.html" target="_blank">New here? Read all the results in plain words →</a>` : ""}</div>`;
  const body = sec("hard", "DV hard tier · 8 escaped bugs", "Each unit testbench passes on the buggy design; the bug only shows in the hidden reference test and the formal properties.")
    + sec("cvdp", "NVIDIA CVDP · debugging problems (cid016)", "NVIDIA's own bug reports, graded by each problem's cocotb harness. No testbench is given: the agent must reproduce the bug first.")
    + sec("local", "Local model (offline)", "Same agent with an open model in LM Studio, running on the computer itself.")
    + sec("main", "Main benchmark · 40 cases", "Bugs, tool failures, prompt injection, denied approvals, missing information and crash recovery.")
    + (r.dashboards.length ? `<p class="note">Full dashboards: ${r.dashboards.map((d) => `<a class="link" href="/dashboard/${d}" target="_blank">${d}</a>`).join(" · ")}</p>` : "");
  box.innerHTML = body ? intro + body : `<div class="empty small">No evaluation results yet.</div>`;
}

// light / dark: follows the computer's setting until the button picks one, which is remembered
$("#theme").addEventListener("click", () => {
  const root = document.documentElement;
  const dark = root.dataset.theme ? root.dataset.theme === "dark" : matchMedia("(prefers-color-scheme: dark)").matches;
  root.dataset.theme = dark ? "light" : "dark";
  try { localStorage.setItem("theme", root.dataset.theme); } catch (e) { /* private window: not remembered */ }
});

init().catch((e) => { document.body.insertAdjacentHTML("afterbegin", `<div class="err" style="padding:8px">UI failed to start: ${esc(e.message)}</div>`); });
