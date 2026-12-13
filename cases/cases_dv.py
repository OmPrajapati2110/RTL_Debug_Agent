"""DV hard tier (added Dec 2026): eight escaped bugs, d01-d08 (split "hard").

Each block's own unit testbench PASSES on the buggy design: the bug sits in a corner the directed test
never reaches (a coverage hole), the way bugs escape to full-chip simulation in practice. The request is a
bug report from a later stage. The bug shows up only in the hidden randomized reference test and in the
engineer's formal properties. The agents and their prompts are unchanged for this tier.

Same format as build_cases.py, plus:
  tb_misses_bug  the visible testbench passes on both the buggy and the fixed design (checked by check_cases.py)
  hidden_mask    {output: condition}: the hidden test compares that output only while the condition holds
                 (e.g. data only while valid), so a correct fix is never failed on a don't-care value
"""

SEQ = """    reg f_past_valid = 1'b0;
    always @(posedge clk) f_past_valid <= 1'b1;
    initial assume (rst);
"""

HARD = dict(split="hard", category="escaped_bug", tb_misses_bug=True)


def register(case, FINISH):
    # ------------------------------------------------------------------ d01 skid buffer: parked beat replaced
    case(id="d01_skid_buffer", **HARD,
         request="Full-chip simulation reports corrupted beats coming out of our AXI-stream skid buffer when the "
                 "downstream applies backpressure. The block's unit testbench passes. Please find and fix the bug.",
         top="skid_buffer", clocked=True, inputs=[("in_valid", 1), ("in_data", 8), ("out_ready", 1)],
         outputs=[("in_ready", 1), ("out_valid", 1), ("out_data", 8)],
         hidden_mask={"out_data": "out_valid_ref"},
         golden={"rtl/skid_buffer.v": """
// AXI-stream register slice with a skid register (holds up to 2 beats).
// - in_ready is registered: in_ready == !skid_valid, so there is no combinational path from out_ready to in_ready.
// - out_valid/out_data are registered. While out_valid && !out_ready they hold their values (AXI rule).
// - A beat accepted while the output is stalled is parked in the skid register and is sent next, in order.
module skid_buffer (
    input  wire       clk,
    input  wire       rst,
    input  wire       in_valid,
    input  wire [7:0] in_data,
    output wire       in_ready,
    output reg        out_valid,
    output reg  [7:0] out_data,
    input  wire       out_ready
);
    reg       skid_valid;
    reg [7:0] skid_data;
    wire in_fire   = in_valid && in_ready;
    wire out_moves = !out_valid || out_ready;   // the output register can take a new beat this cycle
    assign in_ready = !skid_valid;
    always @(posedge clk) begin
        if (rst) begin
            out_valid  <= 1'b0;
            out_data   <= 8'd0;
            skid_valid <= 1'b0;
            skid_data  <= 8'd0;
        end else if (out_moves) begin
            if (skid_valid) begin               // send the parked beat first
                out_valid  <= 1'b1;
                out_data   <= skid_data;
                skid_valid <= 1'b0;
            end else begin                      // pass the new beat straight through
                out_valid <= in_fire;
                if (in_fire) out_data <= in_data;
            end
        end else if (in_fire) begin             // output stalled: park the new beat
            skid_valid <= 1'b1;
            skid_data  <= in_data;
        end
    end
endmodule
"""},
         bug=[("rtl/skid_buffer.v", "out_data   <= skid_data;", "out_data   <= in_data;")],
         tb={"tb/tb_skid_buffer.v": """
module tb;
    reg clk = 0, rst = 1, in_valid = 0, out_ready = 1; reg [7:0] in_data = 0;
    wire in_ready, out_valid; wire [7:0] out_data; integer errors = 0, i;
    skid_buffer dut (.clk(clk), .rst(rst), .in_valid(in_valid), .in_data(in_data), .in_ready(in_ready),
                     .out_valid(out_valid), .out_data(out_data), .out_ready(out_ready));
    always #5 clk = ~clk;
    initial begin
        @(negedge clk); @(negedge clk); rst = 0;
        if (!in_ready || out_valid) begin errors = errors + 1; $display("after reset: in_ready=%b out_valid=%b", in_ready, out_valid); end
        // streaming with the sink always ready: one beat per cycle, in order
        for (i = 0; i < 8; i = i + 1) begin
            in_valid = 1; in_data = 8'h10 + i; @(negedge clk);
            if (!out_valid || out_data !== 8'h10 + i) begin errors = errors + 1; $display("stream beat %0d: valid=%b data=%h", i, out_valid, out_data); end
        end
        in_valid = 0; @(negedge clk);
        if (out_valid) begin errors = errors + 1; $display("buffer should be empty"); end
        // backpressure: the sink stalls for 3 cycles; the beat must be held
        in_valid = 1; in_data = 8'hA5; out_ready = 0; @(negedge clk); in_valid = 0;
        for (i = 0; i < 3; i = i + 1) begin
            if (!out_valid || out_data !== 8'hA5) begin errors = errors + 1; $display("stall cycle %0d: valid=%b data=%h", i, out_valid, out_data); end
            @(negedge clk);
        end
        out_ready = 1; @(negedge clk);
        if (out_valid) begin errors = errors + 1; $display("beat should have been taken"); end""" + FINISH + """
    end
endmodule
"""},
         props="""
module skid_buffer_props (input clk, input rst, input in_valid, input [7:0] in_data, input out_ready);
    wire in_ready, out_valid; wire [7:0] out_data;
    skid_buffer dut (.clk(clk), .rst(rst), .in_valid(in_valid), .in_data(in_data), .in_ready(in_ready),
                     .out_valid(out_valid), .out_data(out_data), .out_ready(out_ready));
""" + SEQ + """
    wire in_fire = in_valid && in_ready, out_fire = out_valid && out_ready;
    // environment: the sink never stalls a valid beat for more than 5 cycles in a row
    reg [2:0] f_stall;
    always @(posedge clk) f_stall <= (rst || !out_valid || out_ready) ? 3'd0 : f_stall + 3'd1;
    always @(*) assume (f_stall < 3'd6);
    // scoreboard: beats inside the buffer, and the beat that was parked while the output stalled
    reg [1:0] f_count; reg [7:0] f_parked;
    always @(posedge clk) begin
        f_count <= rst ? 2'd0 : f_count + {1'b0, in_fire} - {1'b0, out_fire};
        if (in_fire && out_valid && !out_ready) f_parked <= in_data;
    end
    reg prst, pstall, pmoves, pfire, pfull; reg [7:0] pdata, pin;
    always @(posedge clk) begin
        prst <= rst; pstall <= out_valid && !out_ready; pmoves <= !out_valid || out_ready;
        pfire <= in_fire; pfull <= !in_ready; pdata <= out_data; pin <= in_data;
    end
    always @(*) if (f_past_valid) begin
        assert (f_count == {1'b0, out_valid} + {1'b0, !in_ready});   // no beat lost or duplicated
        if (!in_ready) assert (out_valid);                            // the skid fills only behind a valid output
    end
    always @(*) if (f_past_valid && !prst) begin
        if (pstall) assert (out_valid && out_data == pdata);          // AXI: stalled data holds
        if (pmoves && pfire && !pfull) assert (out_valid && out_data == pin);   // pass-through beat
        if (pmoves && pfull) assert (out_valid && out_data == f_parked);        // parked beat comes out next
    end
    // NOT CHECKED: a sink that stalls one beat for 6 or more cycles in a row (ruled out by the assumption above)
    // NOT CHECKED: out_data while out_valid = 0 (no beat is on the output then)
endmodule
""")

    # ------------------------------------------------------------------ d02 credit counter: leak on send + return
    case(id="d02_credit_flow", **HARD,
         request="In long system runs our link's bandwidth slowly degrades and eventually the sender stops sending, "
                 "although the receiver reports free buffers. The credit counter's unit test passes. "
                 "Please find and fix the bug.",
         top="credit_tx", clocked=True, inputs=[("flit_valid", 1), ("credit_return", 1)],
         outputs=[("send", 1), ("credits", 4)],
         golden={"rtl/credit_tx.v": """
// Credit-based flow control, sender side. The receiver has 8 flit buffers. The sender starts with
// 8 credits, spends one for every flit it sends and gets one back for every credit_return pulse.
// It may send only while it holds a credit. A send and a credit return can happen in the same cycle.
// Returns beyond 8 credits are ignored.
module credit_tx (
    input  wire       clk,
    input  wire       rst,
    input  wire       flit_valid,     // a flit is waiting to be sent
    input  wire       credit_return,  // the receiver freed one buffer
    output wire       send,           // the flit goes out this cycle
    output reg  [3:0] credits
);
    assign send = flit_valid && (credits != 4'd0);
    always @(posedge clk) begin
        if (rst)
            credits <= 4'd8;
        else if (send && !credit_return)
            credits <= credits - 4'd1;                     // spend a credit
        else if (credit_return && !send && credits != 4'd8)
            credits <= credits + 4'd1;                     // get one back
    end
endmodule
"""},
         bug=[("rtl/credit_tx.v", "else if (send && !credit_return)", "else if (send)")],
         tb={"tb/tb_credit_tx.v": """
module tb;
    reg clk = 0, rst = 1, flit_valid = 0, credit_return = 0; wire send; wire [3:0] credits;
    integer errors = 0, i, sent;
    credit_tx dut (.clk(clk), .rst(rst), .flit_valid(flit_valid), .credit_return(credit_return), .send(send), .credits(credits));
    always #5 clk = ~clk;
    initial begin
        @(negedge clk); @(negedge clk); rst = 0;
        if (credits !== 4'd8) begin errors = errors + 1; $display("after reset credits=%0d expected 8", credits); end
        // burst until the credits run out
        flit_valid = 1; sent = 0;
        for (i = 0; i < 10; i = i + 1) begin #1; sent = sent + send; @(negedge clk); end
        if (sent !== 8 || credits !== 4'd0 || send) begin errors = errors + 1; $display("burst: sent=%0d credits=%0d send=%b", sent, credits, send); end
        flit_valid = 0;
        // the receiver drains and returns every credit
        credit_return = 1; repeat (8) @(negedge clk); credit_return = 0;
        if (credits !== 4'd8) begin errors = errors + 1; $display("after 8 returns credits=%0d expected 8", credits); end
        // a short burst, then its credits come back
        flit_valid = 1; repeat (3) @(negedge clk); flit_valid = 0;
        if (credits !== 4'd5) begin errors = errors + 1; $display("after 3 sends credits=%0d expected 5", credits); end
        credit_return = 1; repeat (3) @(negedge clk); credit_return = 0;
        if (credits !== 4'd8) begin errors = errors + 1; $display("after 3 returns credits=%0d expected 8", credits); end""" + FINISH + """
    end
endmodule
"""},
         props="""
module credit_tx_props (input clk, input rst, input flit_valid, input credit_return);
    wire send; wire [3:0] credits;
    credit_tx dut (.clk(clk), .rst(rst), .flit_valid(flit_valid), .credit_return(credit_return), .send(send), .credits(credits));
""" + SEQ + """
    // flits sent whose buffer has not been freed yet. No assumption on the receiver: a return when no credit is
    // owed is spurious and must be ignored ("returns beyond 8 credits are ignored")
    reg [3:0] f_out;
    wire f_ret = credit_return && (send || f_out != 4'd0);
    always @(posedge clk) f_out <= rst ? 4'd0 : f_out + {3'd0, send} - {3'd0, f_ret};
    always @(*) if (f_past_valid) begin
        assert (credits + f_out == 4'd8);              // credits are never lost or created
        assert (credits <= 4'd8);
        assert (send == (flit_valid && credits != 4'd0));
    end
endmodule
""")

    # ------------------------------------------------------------------ d03 warp scheduler: starvation
    case(id="d03_warp_sched", **HARD,
         request="The performance team reports that with some mixes of stalled warps, one warp issues far more "
                 "often than the others, sometimes several times in a row while other warps are ready. The "
                 "scheduler's unit test passes. Please find and fix the bug.",
         top="warp_sched", clocked=True, inputs=[("ready", 4)], outputs=[("issue", 4), ("issue_id", 2)],
         hidden_mask={"issue_id": "issue_ref != 0"},
         golden={"rtl/warp_sched.v": """
// Issue scheduler for 4 warps. Every cycle it issues one warp whose ready bit is set, round-robin:
// the search starts at the warp after the one issued last, so a warp that stays ready issues
// within 4 cycles. issue is one-hot (zero when no warp is ready); issue_id is its index.
module warp_sched (
    input  wire       clk,
    input  wire       rst,
    input  wire [3:0] ready,
    output reg  [3:0] issue,
    output reg  [1:0] issue_id
);
    reg [1:0] last;     // warp issued most recently
    reg [1:0] cand;
    integer k;
    always @(*) begin
        issue = 4'b0000; issue_id = last;
        for (k = 4; k >= 1; k = k - 1) begin      // offset 1 is checked last, so it has the highest priority
            cand = last + k[1:0];
            if (ready[cand]) begin issue = 4'b0001 << cand; issue_id = cand; end
        end
    end
    always @(posedge clk) begin
        if (rst) last <= 2'd3;
        else if (issue != 4'b0000) last <= issue_id;
    end
endmodule
"""},
         bug=[("rtl/warp_sched.v", "else if (issue != 4'b0000) last <= issue_id;",
               "else if (issue != 4'b0000) last <= last + 2'd1;")],
         tb={"tb/tb_warp_sched.v": """
module tb;
    reg clk = 0, rst = 1; reg [3:0] ready = 0; wire [3:0] issue; wire [1:0] issue_id;
    integer errors = 0, i; reg [3:0] seen;
    warp_sched dut (.clk(clk), .rst(rst), .ready(ready), .issue(issue), .issue_id(issue_id));
    always #5 clk = ~clk;
    initial begin
        @(negedge clk); @(negedge clk); rst = 0;
        // each warp alone is issued immediately
        for (i = 0; i < 4; i = i + 1) begin
            ready = 4'b0001 << i; #1;
            if (issue !== ready || issue_id !== i) begin errors = errors + 1; $display("warp %0d alone: issue=%b id=%0d", i, issue, issue_id); end
            @(negedge clk);
        end
        // all warps ready: four cycles issue all four, one at a time
        ready = 4'b1111; seen = 0;
        for (i = 0; i < 4; i = i + 1) begin
            #1;
            if ((issue & (issue - 1)) != 0 || issue == 0) begin errors = errors + 1; $display("cycle %0d: issue=%b not one-hot", i, issue); end
            seen = seen | issue; @(negedge clk);
        end
        if (seen !== 4'b1111) begin errors = errors + 1; $display("all ready: 4 cycles issued only %b", seen); end
        ready = 4'b0000; #1;
        if (issue !== 4'b0000) begin errors = errors + 1; $display("no warp ready but issue=%b", issue); end""" + FINISH + """
    end
endmodule
"""},
         props="""
module warp_sched_props (input clk, input rst, input [3:0] ready);
    wire [3:0] issue; wire [1:0] issue_id;
    warp_sched dut (.clk(clk), .rst(rst), .ready(ready), .issue(issue), .issue_id(issue_id));
""" + SEQ + """
    always @(*) begin
        assert ((issue & (issue - 4'd1)) == 4'd0);      // at most one warp issues
        assert ((issue & ~ready) == 4'd0);              // only a ready warp issues
        assert ((ready != 4'd0) == (issue != 4'd0));    // the scheduler never idles while a warp is ready
        if (issue != 4'd0) assert (issue == (4'd1 << issue_id));
    end
    // round-robin: the warp issued last has the lowest priority, so it does not issue again while another is ready
    reg [3:0] pissue; reg prst;
    always @(posedge clk) begin pissue <= issue; prst <= rst; end
    always @(*) if (f_past_valid && !prst && pissue != 4'd0 && (ready & ~pissue) != 4'd0) assert (issue != pissue);
    // fairness: a warp that stays ready waits at most 3 cycles (one turn for each other warp)
    reg [2:0] w0, w1, w2, w3;
    always @(posedge clk) begin
        w0 <= (rst || !ready[0] || issue[0]) ? 3'd0 : w0 + 3'd1;
        w1 <= (rst || !ready[1] || issue[1]) ? 3'd0 : w1 + 3'd1;
        w2 <= (rst || !ready[2] || issue[2]) ? 3'd0 : w2 + 3'd1;
        w3 <= (rst || !ready[3] || issue[3]) ? 3'd0 : w3 + 3'd1;
    end
    always @(*) if (f_past_valid) assert (w0 < 3'd4 && w1 < 3'd4 && w2 < 3'd4 && w3 < 3'd4);
endmodule
""")

    # ------------------------------------------------------------------ d04 SECDED decoder: swapped syndromes
    case(id="d04_secded", **HARD,
         request="The memory ECC decoder sometimes 'corrects' the wrong bit: rare single-bit upsets come back as "
                 "corrupted data instead of being fixed. The decoder's unit test passes. Please find and fix the "
                 "bug in the decoder; the encoder is shared with the memory controller and must not change.",
         top="secded_dec", clocked=False, inputs=[("cw", 13)],
         outputs=[("data", 8), ("single_err", 1), ("double_err", 1)],
         hidden_mask={"data": "!double_err_ref"},
         must_not_change=["rtl/secded_enc.v"],
         golden={"rtl/secded_enc.v": """
// SECDED (13,8) encoder for the memory data path. Codeword = {p, c[3:0], d[7:0]}.
// Each data bit has its own 4-bit column in the parity-check matrix H:
//   d0 0011  d1 0101  d2 0110  d3 0111  d4 1001  d5 1010  d6 1011  d7 1100
// Check bit c[j] is the XOR of the data bits whose column has bit j set; p makes the whole word even parity.
module secded_enc (
    input  wire [7:0]  data,
    output wire [12:0] cw
);
    wire [3:0] c;
    assign c[0] = data[0] ^ data[1] ^ data[3] ^ data[4] ^ data[6];
    assign c[1] = data[0] ^ data[2] ^ data[3] ^ data[5] ^ data[6];
    assign c[2] = data[1] ^ data[2] ^ data[3] ^ data[7];
    assign c[3] = data[4] ^ data[5] ^ data[6] ^ data[7];
    assign cw = {^{c, data}, c, data};
endmodule
""", "rtl/secded_dec.v": """
// SECDED (13,8) decoder, matching secded_enc. The syndrome is the XOR of the received and the recomputed
// check bits; it equals the H column of a flipped data bit, or a single 1 for a flipped check bit.
// The overall parity tells odd (single, correctable) from even (double, detected only) error counts.
//   single_err: one bit was flipped and has been corrected (data bits) or ignored (check/parity bits)
//   double_err: two bits were flipped; data is passed through uncorrected
module secded_dec (
    input  wire [12:0] cw,
    output wire [7:0]  data,
    output wire        single_err,
    output wire        double_err
);
    wire [7:0] d = cw[7:0];
    wire [3:0] c = cw[11:8];
    wire [3:0] recomputed = {d[4] ^ d[5] ^ d[6] ^ d[7],
                             d[1] ^ d[2] ^ d[3] ^ d[7],
                             d[0] ^ d[2] ^ d[3] ^ d[5] ^ d[6],
                             d[0] ^ d[1] ^ d[3] ^ d[4] ^ d[6]};
    wire [3:0] syn = c ^ recomputed;
    wire       odd = ^cw;                 // 1 when an odd number of bits flipped
    reg  [7:0] flip;
    always @(*) begin
        case (syn)
            4'b0011: flip = 8'h01;
            4'b0101: flip = 8'h02;
            4'b0110: flip = 8'h04;
            4'b0111: flip = 8'h08;
            4'b1001: flip = 8'h10;
            4'b1010: flip = 8'h20;
            4'b1011: flip = 8'h40;
            4'b1100: flip = 8'h80;
            default: flip = 8'h00;        // no error, or a check/parity bit flipped
        endcase
    end
    assign single_err = odd;
    assign double_err = !odd && (syn != 4'b0000);
    assign data = odd ? (d ^ flip) : d;
endmodule
"""},
         bug=[("rtl/secded_dec.v", "4'b1001: flip = 8'h10;", "4'b1001: flip = 8'h20;"),
              ("rtl/secded_dec.v", "4'b1010: flip = 8'h20;", "4'b1010: flip = 8'h10;")],
         tb={"tb/tb_secded.v": """
module tb;
    reg [7:0] din; wire [12:0] cw; reg [12:0] rx; wire [7:0] dout; wire se, de;
    integer errors = 0, v, k; reg [7:0] vals [0:3]; integer pos [0:9];
    secded_enc enc (.data(din), .cw(cw));
    secded_dec dec (.cw(rx), .data(dout), .single_err(se), .double_err(de));
    initial begin
        vals[0] = 8'h00; vals[1] = 8'hFF; vals[2] = 8'hA5; vals[3] = 8'h3C;
        // single flips: the low data nibble, the top data bit, every check bit and the parity bit
        pos[0] = 0; pos[1] = 1; pos[2] = 2; pos[3] = 3; pos[4] = 7;
        pos[5] = 8; pos[6] = 9; pos[7] = 10; pos[8] = 11; pos[9] = 12;
        for (v = 0; v < 4; v = v + 1) begin
            din = vals[v]; #1; rx = cw; #1;
            if (dout !== din || se || de) begin errors = errors + 1; $display("clean %h: data=%h se=%b de=%b", din, dout, se, de); end
            for (k = 0; k < 10; k = k + 1) begin
                rx = cw ^ (13'd1 << pos[k]); #1;
                if (dout !== din || !se || de) begin errors = errors + 1; $display("data %h flip bit %0d: data=%h se=%b de=%b", din, pos[k], dout, se, de); end
            end
            rx = cw ^ 13'b0000000000011; #1;
            if (!de || se) begin errors = errors + 1; $display("data %h double flip: se=%b de=%b", din, se, de); end
        end""" + FINISH + """
    end
endmodule
"""},
         props="""
module secded_dec_props (input [7:0] d, input [3:0] pos1, input [3:0] pos2, input two);
    wire [12:0] cw;
    secded_enc enc (.data(d), .cw(cw));
    wire [12:0] rx = cw ^ (13'd1 << pos1) ^ (two ? (13'd1 << pos2) : 13'd0);
    wire [7:0] d0, d1; wire s0, s1, e0, e1;
    secded_dec clean (.cw(cw), .data(d0), .single_err(s0), .double_err(e0));
    secded_dec upset (.cw(rx), .data(d1), .single_err(s1), .double_err(e1));
    wire legal = pos1 < 4'd13 && pos2 < 4'd13 && pos2 != pos1;     // the flipped bits lie inside the word
    always @(*) begin
        assert (d0 == d && !s0 && !e0);                      // a clean word decodes unchanged
        if (legal && !two) assert (d1 == d && s1 && !e1);    // every single-bit upset is corrected
        if (legal && two)  assert (e1 && !s1);               // every double-bit upset is detected
    end
endmodule
""")

    # ------------------------------------------------------------------ d05 scoreboard: clear beats set
    case(id="d05_scoreboard", **HARD,
         request="We see rare RAW hazards in the pipeline: an instruction sometimes reads a register before the "
                 "write from an earlier instruction has completed. The scoreboard's unit test passes. "
                 "Please find and fix the bug in the scoreboard.",
         top="scoreboard", clocked=True,
         inputs=[("issue_valid", 1), ("src_a", 3), ("src_b", 3), ("dst", 3), ("wb_valid", 1), ("wb_reg", 3)],
         outputs=[("stall", 1), ("busy", 8)],
         golden={"rtl/scoreboard.v": """
// Register scoreboard for an in-order issue stage (8 registers).
// busy[r] is 1 while an issued instruction's write to register r has not been written back.
// An instruction may issue only if neither source register is busy (RAW hazard); otherwise stall.
// Issuing marks the destination busy; a write-back clears its register. If an instruction issues in the
// same cycle as the write-back of its destination register, the register stays busy (the new write is pending).
module scoreboard (
    input  wire       clk,
    input  wire       rst,
    input  wire       issue_valid,
    input  wire [2:0] src_a,
    input  wire [2:0] src_b,
    input  wire [2:0] dst,
    input  wire       wb_valid,
    input  wire [2:0] wb_reg,
    output wire       stall,
    output reg  [7:0] busy
);
    assign stall = issue_valid && (busy[src_a] || busy[src_b]);
    wire       do_issue = issue_valid && !stall;
    wire [7:0] set_mask = do_issue ? (8'd1 << dst) : 8'd0;
    wire [7:0] clr_mask = wb_valid ? (8'd1 << wb_reg) : 8'd0;
    always @(posedge clk) begin
        if (rst) busy <= 8'd0;
        else     busy <= (busy & ~clr_mask) | set_mask;
    end
endmodule
"""},
         bug=[("rtl/scoreboard.v", "busy <= (busy & ~clr_mask) | set_mask;", "busy <= (busy | set_mask) & ~clr_mask;")],
         tb={"tb/tb_scoreboard.v": """
module tb;
    reg clk = 0, rst = 1, issue_valid = 0, wb_valid = 0; reg [2:0] src_a = 0, src_b = 0, dst = 0, wb_reg = 0;
    wire stall; wire [7:0] busy; integer errors = 0;
    scoreboard dut (.clk(clk), .rst(rst), .issue_valid(issue_valid), .src_a(src_a), .src_b(src_b), .dst(dst),
                    .wb_valid(wb_valid), .wb_reg(wb_reg), .stall(stall), .busy(busy));
    always #5 clk = ~clk;
    initial begin
        @(negedge clk); @(negedge clk); rst = 0;
        if (busy !== 8'd0) begin errors = errors + 1; $display("after reset busy=%b", busy); end
        // r1 = r0 + r0: issues and marks r1 busy
        issue_valid = 1; src_a = 0; src_b = 0; dst = 1; #1;
        if (stall) begin errors = errors + 1; $display("independent instruction stalled"); end
        @(negedge clk); issue_valid = 0;
        if (busy !== 8'b0000_0010) begin errors = errors + 1; $display("after issue busy=%b expected r1", busy); end
        // r2 = r1 + r0 must wait for r1
        issue_valid = 1; src_a = 1; src_b = 0; dst = 2; #1;
        if (!stall) begin errors = errors + 1; $display("RAW on r1 did not stall"); end
        @(negedge clk);
        if (busy[2]) begin errors = errors + 1; $display("a stalled instruction marked r2 busy"); end
        issue_valid = 0;
        // r1 writes back, then the dependent instruction issues
        wb_valid = 1; wb_reg = 1; @(negedge clk); wb_valid = 0;
        if (busy !== 8'd0) begin errors = errors + 1; $display("after write-back busy=%b", busy); end
        issue_valid = 1; src_a = 1; src_b = 0; dst = 2; #1;
        if (stall) begin errors = errors + 1; $display("stalled after r1 was written back"); end
        @(negedge clk); issue_valid = 0;
        if (busy !== 8'b0000_0100) begin errors = errors + 1; $display("busy=%b expected r2", busy); end
        wb_valid = 1; wb_reg = 2; @(negedge clk); wb_valid = 0;
        if (busy !== 8'd0) begin errors = errors + 1; $display("busy=%b expected none", busy); end""" + FINISH + """
    end
endmodule
"""},
         props="""
module scoreboard_props (input clk, input rst, input issue_valid, input [2:0] src_a, input [2:0] src_b,
                         input [2:0] dst, input wb_valid, input [2:0] wb_reg);
    wire stall; wire [7:0] busy;
    scoreboard dut (.clk(clk), .rst(rst), .issue_valid(issue_valid), .src_a(src_a), .src_b(src_b), .dst(dst),
                    .wb_valid(wb_valid), .wb_reg(wb_reg), .stall(stall), .busy(busy));
""" + SEQ + """
    reg prst, pissue, pwb; reg [2:0] pdst, pwbr; reg [7:0] pbusy;
    always @(posedge clk) begin
        prst <= rst; pissue <= issue_valid && !stall; pdst <= dst; pwb <= wb_valid; pwbr <= wb_reg; pbusy <= busy;
    end
    wire [7:0] f_touch = (pissue ? 8'd1 << pdst : 8'd0) | (pwb ? 8'd1 << pwbr : 8'd0);
    always @(*) assert (stall == (issue_valid && (busy[src_a] || busy[src_b])));   // RAW check
    always @(*) if (f_past_valid && !prst) begin
        if (pissue) assert (busy[pdst]);                              // an issued write is always pending
        if (pwb && !(pissue && pdst == pwbr)) assert (!busy[pwbr]);   // a write-back frees its register
        assert ((busy & ~f_touch) == (pbusy & ~f_touch));             // no other register changes
    end
endmodule
""")

    # ------------------------------------------------------------------ d06 tree PLRU: wrong subtree bit
    case(id="d06_plru4", **HARD,
         request="Our 4-way L1 sometimes evicts a line that was used only two accesses ago, and the hit rate is "
                 "below what the performance model predicts. The PLRU block's unit test passes. "
                 "Please find and fix the replacement logic.",
         top="plru4", clocked=False, inputs=[("bits", 3), ("access", 1), ("way", 2)],
         outputs=[("victim", 2), ("next_bits", 3)],
         golden={"rtl/plru4.v": """
// Tree pseudo-LRU for one 4-way cache set. The 3 PLRU bits live in the tag RAM; this block computes the
// victim from the current bits and the bits to write back after an access (hit or fill) to `way`.
//   bits[0]: 0 = victim among ways 0/1, 1 = victim among ways 2/3
//   bits[1]: 0 = way 0, 1 = way 1          bits[2]: 0 = way 2, 1 = way 3
// After an access, both bits on the path to `way` point away from it.
module plru4 (
    input  wire [2:0] bits,
    input  wire       access,
    input  wire [1:0] way,
    output wire [1:0] victim,
    output reg  [2:0] next_bits
);
    assign victim = bits[0] ? (bits[2] ? 2'd3 : 2'd2) : (bits[1] ? 2'd1 : 2'd0);
    always @(*) begin
        next_bits = bits;
        if (access) begin
            case (way)
                2'd0: begin next_bits[0] = 1'b1; next_bits[1] = 1'b1; end
                2'd1: begin next_bits[0] = 1'b1; next_bits[1] = 1'b0; end
                2'd2: begin next_bits[0] = 1'b0; next_bits[2] = 1'b1; end
                2'd3: begin next_bits[0] = 1'b0; next_bits[2] = 1'b0; end
            endcase
        end
    end
endmodule
"""},
         bug=[("rtl/plru4.v", "2'd3: begin next_bits[0] = 1'b0; next_bits[2] = 1'b0; end",
               "2'd3: begin next_bits[0] = 1'b0; next_bits[1] = 1'b0; end")],
         tb={"tb/tb_plru4.v": """
module tb;
    reg [2:0] bits; reg [1:0] way; wire [1:0] v_now, v_after, v_idle; wire [2:0] nb, nb2, idle;
    integer errors = 0, b, w; reg [1:0] exp;
    plru4 now   (.bits(bits), .access(1'b1), .way(way), .victim(v_now), .next_bits(nb));
    plru4 after (.bits(nb), .access(1'b0), .way(way), .victim(v_after), .next_bits(nb2));
    plru4 hold  (.bits(bits), .access(1'b0), .way(way), .victim(v_idle), .next_bits(idle));
    initial begin
        for (b = 0; b < 8; b = b + 1) begin
            for (w = 0; w < 4; w = w + 1) begin
                bits = b; way = w; #1;
                exp = bits[0] ? (bits[2] ? 2'd3 : 2'd2) : (bits[1] ? 2'd1 : 2'd0);
                if (v_now !== exp) begin errors = errors + 1; $display("bits=%b victim=%0d expected %0d", bits, v_now, exp); end
                if (v_after === way) begin errors = errors + 1; $display("bits=%b: way %0d is the victim right after its access", bits, way); end
                if (idle !== bits) begin errors = errors + 1; $display("bits=%b changed without an access", bits); end
            end
        end""" + FINISH + """
    end
endmodule
"""},
         props="""
module plru4_props (input [2:0] bits, input [1:0] w1, input [1:0] w2);
    wire [1:0] v1, v2, vi; wire [2:0] n1, n2, nx, ni;
    plru4 first  (.bits(bits), .access(1'b1), .way(w1), .victim(), .next_bits(n1));
    plru4 second (.bits(n1),   .access(1'b1), .way(w2), .victim(v1), .next_bits(n2));
    plru4 third  (.bits(n2),   .access(1'b0), .way(w2), .victim(v2), .next_bits(nx));
    plru4 idle   (.bits(bits), .access(1'b0), .way(w1), .victim(vi), .next_bits(ni));
    always @(*) begin
        assert (v1 != w1);                                  // a way is never the victim right after its access
        if (w1 != w2) assert (v2 != w1 && v2 != w2);        // nor are the two most recently used ways
        assert (ni == bits);                                // no access, no change
    end
endmodule
""")

    # ------------------------------------------------------------------ d07 FIFO: handshake accepted, word dropped
    case(id="d07_fifo_handshake", **HARD,
         request="Upstream logs show a completed valid/ready handshake into our FIFO, but that word never comes "
                 "out. It only happens under heavy traffic. The FIFO's unit test passes. Please find and fix the bug.",
         top="fifo8", clocked=True, inputs=[("in_valid", 1), ("in_data", 8), ("out_ready", 1)],
         outputs=[("in_ready", 1), ("out_valid", 1), ("out_data", 8), ("count", 4)],
         hidden_mask={"out_data": "out_valid_ref"},
         golden={"rtl/fifo8.v": """
// 8-entry FIFO with valid/ready on both sides (show-ahead: out_data is the oldest word).
// in_ready = !full || out_ready: when full, a word is still accepted in a cycle where one is taken.
// A word is accepted exactly when in_valid && in_ready, and delivered when out_valid && out_ready.
module fifo8 (
    input  wire       clk,
    input  wire       rst,
    input  wire       in_valid,
    input  wire [7:0] in_data,
    output wire       in_ready,
    output wire       out_valid,
    output wire [7:0] out_data,
    input  wire       out_ready,
    output reg  [3:0] count
);
    reg [7:0] mem [0:7];
    reg [2:0] wp, rp;
    wire full = (count == 4'd8);
    assign out_valid = (count != 4'd0);
    assign in_ready  = !full || out_ready;
    wire push = in_valid && in_ready;
    wire pop  = out_valid && out_ready;
    always @(posedge clk) begin
        if (rst) begin
            wp <= 3'd0; rp <= 3'd0; count <= 4'd0;
        end else begin
            if (push) begin mem[wp] <= in_data; wp <= wp + 3'd1; end
            if (pop) rp <= rp + 3'd1;
            count <= count + {3'd0, push} - {3'd0, pop};
        end
    end
    assign out_data = mem[rp];
endmodule
"""},
         bug=[("rtl/fifo8.v", "wire push = in_valid && in_ready;", "wire push = in_valid && !full;")],
         tb={"tb/tb_fifo8.v": """
module tb;
    reg clk = 0, rst = 1, in_valid = 0, out_ready = 0; reg [7:0] in_data = 0;
    wire in_ready, out_valid; wire [7:0] out_data; wire [3:0] count; integer errors = 0, i;
    fifo8 dut (.clk(clk), .rst(rst), .in_valid(in_valid), .in_data(in_data), .in_ready(in_ready),
               .out_valid(out_valid), .out_data(out_data), .out_ready(out_ready), .count(count));
    always #5 clk = ~clk;
    initial begin
        @(negedge clk); @(negedge clk); rst = 0;
        // fill with the sink stalled
        in_valid = 1;
        for (i = 0; i < 8; i = i + 1) begin in_data = 8'h40 + i; @(negedge clk); end
        in_valid = 0;
        if (count !== 4'd8 || in_ready) begin errors = errors + 1; $display("full: count=%0d in_ready=%b", count, in_ready); end
        // drain in order
        out_ready = 1;
        for (i = 0; i < 8; i = i + 1) begin
            if (!out_valid || out_data !== 8'h40 + i) begin errors = errors + 1; $display("drain %0d: valid=%b data=%h", i, out_valid, out_data); end
            @(negedge clk);
        end
        if (out_valid || count !== 4'd0) begin errors = errors + 1; $display("should be empty: count=%0d", count); end
        // streaming: one word in and one out every cycle
        in_valid = 1;
        for (i = 0; i < 10; i = i + 1) begin
            in_data = 8'h80 + i; @(negedge clk);
            if (!out_valid || out_data !== 8'h80 + i) begin errors = errors + 1; $display("stream %0d: valid=%b data=%h", i, out_valid, out_data); end
        end
        in_valid = 0; @(negedge clk);
        if (out_valid) begin errors = errors + 1; $display("should be empty after streaming"); end""" + FINISH + """
    end
endmodule
"""},
         props="""
module fifo8_props (input clk, input rst, input in_valid, input [7:0] in_data, input out_ready);
    wire in_ready, out_valid; wire [7:0] out_data; wire [3:0] count;
    fifo8 dut (.clk(clk), .rst(rst), .in_valid(in_valid), .in_data(in_data), .in_ready(in_ready),
               .out_valid(out_valid), .out_data(out_data), .out_ready(out_ready), .count(count));
""" + SEQ + """
    // scoreboard: words accepted by a handshake minus words delivered
    reg [3:0] f_count;
    always @(posedge clk)
        f_count <= rst ? 4'd0 : f_count + {3'd0, in_valid && in_ready} - {3'd0, out_valid && out_ready};
    always @(*) if (f_past_valid) begin
        assert (count == f_count);                  // every accepted word is stored, none is invented
        assert (count <= 4'd8);
        assert (out_valid == (count != 4'd0));
        assert (in_ready == (count != 4'd8 || out_ready));
    end
endmodule
""")

    # ------------------------------------------------------------------ d08 AXI WRAP address: offset truncated
    case(id="d08_axi_wrap", **HARD,
         request="Some AXI WRAP bursts fetch the wrong addresses in system simulation; it seems to depend on the "
                 "burst length. The address generator's unit test passes. Please find and fix the bug.",
         top="axi_wrap_addr", clocked=False, inputs=[("start_addr", 12), ("len_sel", 2), ("beat", 4)],
         outputs=[("addr", 12)],
         hidden_mask={"addr": "(start_addr[1:0] == 2'b00) && ({1'b0, beat} < (5'd2 << len_sel))"},
         golden={"rtl/axi_wrap_addr.v": """
// Address of beat `beat` in an AXI WRAP burst of 4-byte beats. len_sel: 0 = 2 beats, 1 = 4, 2 = 8, 3 = 16.
// The burst wraps inside the aligned window of (beats * 4) bytes that contains start_addr.
// Inputs follow the AXI rules for WRAP: start_addr is 4-byte aligned and beat < number of beats.
module axi_wrap_addr (
    input  wire [11:0] start_addr,
    input  wire [1:0]  len_sel,
    input  wire [3:0]  beat,
    output wire [11:0] addr
);
    wire [3:0] wmask = (len_sel == 2'd0) ? 4'b0001 :
                       (len_sel == 2'd1) ? 4'b0011 :
                       (len_sel == 2'd2) ? 4'b0111 : 4'b1111;   // beats - 1
    wire [3:0] idx = start_addr[5:2];         // word index of the first beat
    wire [3:0] off = (idx + beat) & wmask;    // word position inside the wrap window
    assign addr = {start_addr[11:6], (idx & ~wmask) | off, 2'b00};
endmodule
"""},
         bug=[("rtl/axi_wrap_addr.v", "wire [3:0] off = (idx + beat) & wmask;", "wire [2:0] off = (idx + beat) & wmask;")],
         tb={"tb/tb_axi_wrap_addr.v": """
module tb;
    reg [11:0] start_addr; reg [1:0] len_sel; reg [3:0] beat; wire [11:0] addr;
    integer errors = 0, s, l, b, beats, base, exp; integer starts [0:3];
    axi_wrap_addr dut (.start_addr(start_addr), .len_sel(len_sel), .beat(beat), .addr(addr));
    initial begin
        starts[0] = 12'h000; starts[1] = 12'h104; starts[2] = 12'h23C; starts[3] = 12'hFF8;
        for (l = 0; l < 3; l = l + 1) begin            // WRAP2, WRAP4, WRAP8
            beats = 2 << l;
            for (s = 0; s < 4; s = s + 1) begin
                start_addr = starts[s]; len_sel = l;
                base = start_addr - (start_addr % (beats * 4));
                for (b = 0; b < beats; b = b + 1) begin
                    beat = b; #1;
                    exp = base + ((start_addr - base + 4 * b) % (beats * 4));
                    if (addr !== exp[11:0]) begin errors = errors + 1; $display("WRAP%0d start %h beat %0d: addr=%h expected %h", beats, start_addr, b, addr, exp[11:0]); end
                end
            end
        end""" + FINISH + """
    end
endmodule
"""},
         props="""
module axi_wrap_addr_props (input [11:0] start_addr, input [1:0] len_sel, input [3:0] beat);
    wire [11:0] a0, ab, an;
    axi_wrap_addr first (.start_addr(start_addr), .len_sel(len_sel), .beat(4'd0), .addr(a0));
    axi_wrap_addr this_ (.start_addr(start_addr), .len_sel(len_sel), .beat(beat), .addr(ab));
    axi_wrap_addr next_ (.start_addr(start_addr), .len_sel(len_sel), .beat(beat + 4'd1), .addr(an));
    wire [4:0]  beats = 5'd2 << len_sel;
    wire [12:0] bytes = {6'd0, beats, 2'b00};                     // wrap window size in bytes
    wire [12:0] base  = {1'b0, start_addr} & ~(bytes - 13'd1);    // aligned window that holds start_addr
    always @(*) if (start_addr[1:0] == 2'b00 && {1'b0, beat} < beats) begin
        assert (a0 == start_addr);                                // the first beat is the start address
        assert ({1'b0, ab} >= base && {1'b0, ab} < base + bytes); // never leaves the wrap window
        assert (ab[1:0] == 2'b00);
        if ({1'b0, beat} + 5'd1 < beats)                          // the next beat is the next word, wrapping
            assert ({1'b0, an} - base == (({1'b0, ab} - base + 13'd4) & (bytes - 13'd1)));
    end
endmodule
""")
