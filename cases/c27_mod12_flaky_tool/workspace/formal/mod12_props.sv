module mod12_props (input clk, input rst, input en);
    wire [3:0] q;
    mod12 dut (.clk(clk), .rst(rst), .en(en), .q(q));
    reg f_past_valid = 1'b0;
    always @(posedge clk) f_past_valid <= 1'b1;
    initial assume (rst);

    reg [3:0] pq; reg prst, pen;
    always @(posedge clk) begin pq <= q; prst <= rst; pen <= en; end
    always @(posedge clk) if (f_past_valid) begin
        assert (q <= 4'd11);
        if (prst) assert (q == 4'd0);
        else if (pen) assert (q == ((pq == 4'd11) ? 4'd0 : pq + 4'd1));
        else assert (q == pq);
    end
endmodule
