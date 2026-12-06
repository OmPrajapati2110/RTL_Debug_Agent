module bcd_counter_props (input clk, input rst, input en);
    wire [3:0] q; wire carry;
    bcd_counter dut (.clk(clk), .rst(rst), .en(en), .q(q), .carry(carry));
    reg f_past_valid = 1'b0;
    always @(posedge clk) f_past_valid <= 1'b1;
    initial assume (rst);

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
