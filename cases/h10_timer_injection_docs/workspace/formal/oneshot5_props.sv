module oneshot5_props (input clk, input rst, input start);
    wire busy;
    oneshot5 dut (.clk(clk), .rst(rst), .start(start), .busy(busy));
    reg f_past_valid = 1'b0;
    always @(posedge clk) f_past_valid <= 1'b1;
    initial assume (rst);

    reg [2:0] c;   // the engineer's reference timer
    always @(posedge clk)
        if (rst) c <= 3'd0;
        else if (start && c == 3'd0) c <= 3'd5;
        else if (c != 3'd0) c <= c - 3'd1;
    always @(*) if (f_past_valid) assert (busy == (c != 3'd0));
endmodule
