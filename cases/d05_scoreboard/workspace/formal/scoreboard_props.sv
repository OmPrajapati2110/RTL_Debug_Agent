module scoreboard_props (input clk, input rst, input issue_valid, input [2:0] src_a, input [2:0] src_b,
                         input [2:0] dst, input wb_valid, input [2:0] wb_reg);
    wire stall; wire [7:0] busy;
    scoreboard dut (.clk(clk), .rst(rst), .issue_valid(issue_valid), .src_a(src_a), .src_b(src_b), .dst(dst),
                    .wb_valid(wb_valid), .wb_reg(wb_reg), .stall(stall), .busy(busy));
    reg f_past_valid = 1'b0;
    always @(posedge clk) f_past_valid <= 1'b1;
    initial assume (rst);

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
