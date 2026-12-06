module johnson4_props (input clk, input rst);
    wire [3:0] q;
    johnson4 dut (.clk(clk), .rst(rst), .q(q));
    reg f_past_valid = 1'b0;
    always @(posedge clk) f_past_valid <= 1'b1;
    initial assume (rst);

    reg [3:0] pq; reg prst;
    always @(posedge clk) begin pq <= q; prst <= rst; end
    always @(posedge clk) if (f_past_valid) begin
        if (prst) assert (q == 4'b0000);
        else assert (q == {pq[2:0], ~pq[3]});   // shift left, feed back the inverted MSB
    end
endmodule
