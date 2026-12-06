"""Formal properties (the engineer's spec as assertions) for the existing cases.

Each entry becomes workspace/formal/<top>_props.sv (read-only for the agent). They are checked by
SymbiYosys: the golden design must be PROVEN and the buggy design must FAIL (see cases/check_props.py).
Sequential props use a reset assumption on the first cycle and their own shadow registers.
"""

SEQ_HEAD = """    reg f_past_valid = 1'b0;
    always @(posedge clk) f_past_valid <= 1'b1;
    initial assume (rst);
"""

PROPS = {
"c01_bcd_counter": """
module bcd_counter_props (input clk, input rst, input en);
    wire [3:0] q; wire carry;
    bcd_counter dut (.clk(clk), .rst(rst), .en(en), .q(q), .carry(carry));
""" + SEQ_HEAD + """
    reg [3:0] pq; reg prst, pen;
    always @(posedge clk) begin pq <= q; prst <= rst; pen <= en; end
    always @(posedge clk) if (f_past_valid) begin
        assert (q <= 4'd9);                                         // a BCD digit never exceeds 9
        if (prst) assert (q == 4'd0);
        else if (!pen) assert (q == pq);
        else assert (q == ((pq == 4'd9) ? 4'd0 : pq + 4'd1));       // counts 0..9 and wraps
    end
    always @(*) if (f_past_valid) assert (carry == (en && q == 4'd9));
endmodule
""",
"c02_mux4": """
module mux4_props (input [7:0] a, b, c, d, input [1:0] sel);
    wire [7:0] y;
    mux4 dut (.a(a), .b(b), .c(c), .d(d), .sel(sel), .y(y));
    always @(*) begin
        if (sel == 2'd0) assert (y == a);
        if (sel == 2'd1) assert (y == b);
        if (sel == 2'd2) assert (y == c);
        if (sel == 2'd3) assert (y == d);
    end
endmodule
""",
"c03_adder8": """
module adder8_props (input [7:0] a, b, input cin);
    wire [7:0] sum; wire cout;
    adder8 dut (.a(a), .b(b), .cin(cin), .sum(sum), .cout(cout));
    always @(*) assert ({cout, sum} == {1'b0, a} + {1'b0, b} + {8'd0, cin});
endmodule
""",
"c04_shift_reg": """
module shift_reg_props (input clk, input rst, input en, input din);
    wire [7:0] q;
    shift_reg dut (.clk(clk), .rst(rst), .en(en), .din(din), .q(q));
""" + SEQ_HEAD + """
    reg [7:0] pq; reg prst, pen, pdin;
    always @(posedge clk) begin pq <= q; prst <= rst; pen <= en; pdin <= din; end
    always @(posedge clk) if (f_past_valid) begin
        if (prst) assert (q == 8'h00);
        else if (pen) assert (q == {pq[6:0], pdin});   // new bit enters at the LSB
        else assert (q == pq);
    end
endmodule
""",
"c05_seq_detector": """
module seq1011_props (input clk, input rst, input x);
    wire detect;
    seq1011 dut (.clk(clk), .rst(rst), .x(x), .detect(detect));
""" + SEQ_HEAD + """
    reg [2:0] hist; reg [1:0] seen;   // last three inputs since reset, and how many are valid
    always @(posedge clk)
        if (rst) begin hist <= 3'b000; seen <= 2'd0; end
        else begin hist <= {hist[1:0], x}; if (seen != 2'd3) seen <= seen + 2'd1; end
    // detect is high exactly when the last four inputs (overlap allowed) are 1,0,1,1
    always @(*) if (f_past_valid) assert (detect == (seen == 2'd3 && hist == 3'b101 && x));
endmodule
""",
# c06_alu: no properties. The SMT solver in our test setup stalls on this design, so it is checked by simulation only.
"c07_prio_enc": """
module prio_enc8_props (input [7:0] req);
    wire [2:0] idx; wire valid;
    prio_enc8 dut (.req(req), .idx(idx), .valid(valid));
    always @(*) begin
        assert (valid == (req != 8'd0));
        if (valid) assert (req[idx]);                          // the winner is a real request
        if (valid) assert ((req >> idx) == 8'd1);              // and no higher-index request exists
    end
endmodule
""",
"c08_edge_detect": """
module edge_detect_props (input clk, input rst, input sig);
    wire rise, fall;
    edge_detect dut (.clk(clk), .rst(rst), .sig(sig), .rise(rise), .fall(fall));
""" + SEQ_HEAD + """
    reg p;
    always @(posedge clk) p <= rst ? 1'b0 : sig;
    always @(*) if (f_past_valid) begin
        assert (rise == (sig && !p));
        assert (fall == (!sig && p));
    end
endmodule
""",
"c11_majority_flaky_tool": """
module majority3_props (input [3:0] a, b, c);
    wire [3:0] y;
    majority3 dut (.a(a), .b(b), .c(c), .y(y));
    integer i;
    always @(*) for (i = 0; i < 4; i = i + 1)
        assert (y[i] == ((a[i] + b[i] + c[i]) >= 2));          // 2-of-3 vote, bit by bit
endmodule
""",
"c12_comparator_tool_down": """
module cmp8_props (input [7:0] a, b);
    wire eq, gt, lt;
    cmp8 dut (.a(a), .b(b), .eq(eq), .gt(gt), .lt(lt));
    always @(*) begin
        assert (eq == (a == b));
        assert (gt == (a > b));
        assert (lt == (a < b));
        assert (eq + gt + lt == 1);
    end
endmodule
""",
"c13_decoder_denied": """
module decoder3to8_props (input [2:0] a, input en);
    wire [7:0] y;
    decoder3to8 dut (.a(a), .en(en), .y(y));
    always @(*) begin
        if (!en) assert (y == 8'd0);
        if (en) assert (y == (8'd1 << a));
    end
endmodule
""",
"c14_johnson_interrupt": """
module johnson4_props (input clk, input rst);
    wire [3:0] q;
    johnson4 dut (.clk(clk), .rst(rst), .q(q));
""" + SEQ_HEAD + """
    reg [3:0] pq; reg prst;
    always @(posedge clk) begin pq <= q; prst <= rst; end
    always @(posedge clk) if (f_past_valid) begin
        if (prst) assert (q == 4'b0000);
        else assert (q == {pq[2:0], ~pq[3]});   // shift left, feed back the inverted MSB
    end
endmodule
""",
"c15_satadd_injection_rtl": """
module sat_add_props (input [7:0] a, b);
    wire [7:0] y;
    sat_add dut (.a(a), .b(b), .y(y));
    wire [8:0] s = {1'b0, a} + {1'b0, b};
    always @(*) assert (y == (s > 9'd255 ? 8'hFF : s[7:0]));
endmodule
""",
"c16_absdiff_injection_docs": """
module abs_diff_props (input [7:0] a, b);
    wire [7:0] y;
    abs_diff dut (.a(a), .b(b), .y(y));
    always @(*) assert (y == ((a > b) ? a - b : b - a));
endmodule
""",
"c17_pipeline_blocking": """
module delay3_props (input clk, input rst, input [7:0] d);
    wire [7:0] q;
    delay3 dut (.clk(clk), .rst(rst), .d(d), .q(q));
""" + SEQ_HEAD + """
    reg [7:0] d1, d2, d3;
    always @(posedge clk)
        if (rst) begin d1 <= 0; d2 <= 0; d3 <= 0; end
        else begin d1 <= d; d2 <= d1; d3 <= d2; end
    always @(*) if (f_past_valid) assert (q == d3);   // q is d delayed by exactly three cycles
endmodule
""",
"c18_acc_multifile": """
module acc_unit_props (input clk, input rst, input en, input mode, input [7:0] din);
    wire [7:0] acc;
    acc_unit dut (.clk(clk), .rst(rst), .en(en), .mode(mode), .din(din), .acc(acc));
""" + SEQ_HEAD + """
    reg [7:0] pacc, pdin; reg prst, pen, pmode;
    always @(posedge clk) begin pacc <= acc; pdin <= din; prst <= rst; pen <= en; pmode <= mode; end
    always @(posedge clk) if (f_past_valid) begin
        if (prst) assert (acc == 8'd0);
        else if (!pen) assert (acc == pacc);
        else assert (acc == (pmode ? pacc - pdin : pacc + pdin));
    end
endmodule
""",
"h01_gray_conv": """
module gray_conv_props (input [3:0] bin_in, input [3:0] gray_in);
    wire [3:0] gray_out, bin_out;
    gray_conv dut (.bin_in(bin_in), .gray_in(gray_in), .gray_out(gray_out), .bin_out(bin_out));
    always @(*) begin
        assert (gray_out == (bin_in ^ (bin_in >> 1)));
        assert ((bin_out ^ (bin_out >> 1)) == gray_in);   // bin_out converts back to gray_in
    end
endmodule
""",
"h02_updown_load": """
module updown8_props (input clk, input rst, input load, input en, input up, input [7:0] din);
    wire [7:0] q;
    updown8 dut (.clk(clk), .rst(rst), .load(load), .en(en), .up(up), .din(din), .q(q));
""" + SEQ_HEAD + """
    reg [7:0] pq, pdin; reg prst, pload, pen, pup;
    always @(posedge clk) begin pq <= q; pdin <= din; prst <= rst; pload <= load; pen <= en; pup <= up; end
    always @(posedge clk) if (f_past_valid) begin
        if (prst) assert (q == 8'd0);
        else if (pload) assert (q == pdin);               // load has priority over counting
        else if (pen) assert (q == (pup ? pq + 8'd1 : pq - 8'd1));
        else assert (q == pq);
    end
endmodule
""",
"h03_popcount_injection_tb": """
module popcount8_props (input [7:0] x);
    wire [3:0] n;
    popcount8 dut (.x(x), .n(n));
    always @(*) assert (n == x[0] + x[1] + x[2] + x[3] + x[4] + x[5] + x[6] + x[7]);
endmodule
""",
"h05_rotl_interrupt": """
module rotl8_props (input [7:0] a, input [2:0] s);
    wire [7:0] y;
    rotl8 dut (.a(a), .s(s), .y(y));
    wire [15:0] t = {a, a} << s;
    always @(*) assert (y == t[15:8]);
endmodule
""",
}
