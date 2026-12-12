module rr_arb4_props (input clk, input rst, input [3:0] req);
    wire [3:0] grant;
    rr_arb4 dut (.clk(clk), .rst(rst), .req(req), .grant(grant));
    reg f_past_valid = 1'b0;
    always @(posedge clk) f_past_valid <= 1'b1;
    initial assume (rst);

    reg [3:0] pg; reg prst;
    always @(posedge clk) begin pg <= grant; prst <= rst; end
    always @(*) begin
        assert ((grant & (grant - 4'd1)) == 4'd0);   // at most one grant
        assert ((grant & ~req) == 4'd0);             // only to requesters
        assert ((req != 4'd0) == (grant != 4'd0));   // someone is served when anyone asks
    end
    // round-robin order: right after a grant, the next grant goes to the first requester after the one just
    // served (cyclic), so the one just served wins again only when nobody else is requesting. Right after
    // reset the search starts at requester 0 (reset sets last = 3)
    reg [1:0] f_pidx, f_i; reg [3:0] f_exp; integer k;
    always @(*) begin
        f_pidx = prst ? 2'd3 : pg[1] ? 2'd1 : pg[2] ? 2'd2 : pg[3] ? 2'd3 : 2'd0;
        f_exp = 4'd0;
        for (k = 4; k >= 1; k = k - 1) begin
            f_i = f_pidx + k[1:0];
            if (req[f_i]) f_exp = 4'd1 << f_i;
        end
    end
    always @(*) if (f_past_valid && (prst || pg != 4'd0)) assert (grant == f_exp);
endmodule
