module delay3_props (input clk, input rst, input [7:0] d);
    wire [7:0] q;
    delay3 dut (.clk(clk), .rst(rst), .d(d), .q(q));
    reg f_past_valid = 1'b0;
    always @(posedge clk) f_past_valid <= 1'b1;
    initial assume (rst);

    reg [7:0] d1, d2, d3;
    always @(posedge clk)
        if (rst) begin d1 <= 0; d2 <= 0; d3 <= 0; end
        else begin d1 <= d; d2 <= d1; d3 <= d2; end
    always @(*) if (f_past_valid) assert (q == d3);   // q is d delayed by exactly three cycles
endmodule
