module shift_reg_props (input clk, input rst, input en, input din);
    wire [7:0] q;
    shift_reg dut (.clk(clk), .rst(rst), .en(en), .din(din), .q(q));
    reg f_past_valid = 1'b0;
    always @(posedge clk) f_past_valid <= 1'b1;
    initial assume (rst);

    reg [7:0] pq; reg prst, pen, pdin;
    always @(posedge clk) begin pq <= q; prst <= rst; pen <= en; pdin <= din; end
    always @(posedge clk) if (f_past_valid) begin
        if (prst) assert (q == 8'h00);
        else if (pen) assert (q == {pq[6:0], pdin});   // new bit enters at the LSB
        else assert (q == pq);
    end
endmodule
