module gray_cnt4_props (input clk, input rst, input en);
    wire [3:0] g;
    gray_cnt4 dut (.clk(clk), .rst(rst), .en(en), .g(g));
    reg f_past_valid = 1'b0;
    always @(posedge clk) f_past_valid <= 1'b1;
    initial assume (rst);

    reg [3:0] b;   // the engineer's binary reference count
    always @(posedge clk) if (rst) b <= 4'd0; else if (en) b <= b + 4'd1;
    always @(*) if (f_past_valid) assert (g == (b ^ (b >> 1)));
endmodule
