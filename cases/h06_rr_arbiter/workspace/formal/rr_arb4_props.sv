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
    // fairness: if someone else is requesting, the one just served does not win again
    always @(*) if (f_past_valid && !prst && pg != 4'd0 && (req & ~pg) != 4'd0) assert (grant != pg);
endmodule
