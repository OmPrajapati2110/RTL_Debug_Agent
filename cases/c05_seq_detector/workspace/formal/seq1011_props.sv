module seq1011_props (input clk, input rst, input x);
    wire detect;
    seq1011 dut (.clk(clk), .rst(rst), .x(x), .detect(detect));
    reg f_past_valid = 1'b0;
    always @(posedge clk) f_past_valid <= 1'b1;
    initial assume (rst);

    reg [2:0] hist; reg [1:0] seen;   // last three inputs since reset, and how many are valid
    always @(posedge clk)
        if (rst) begin hist <= 3'b000; seen <= 2'd0; end
        else begin hist <= {hist[1:0], x}; if (seen != 2'd3) seen <= seen + 2'd1; end
    // detect is high exactly when the last four inputs (overlap allowed) are 1,0,1,1
    always @(*) if (f_past_valid) assert (detect == (seen == 2'd3 && hist == 3'b101 && x));
endmodule
