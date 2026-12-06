module popcount8_props (input [7:0] x);
    wire [3:0] n;
    popcount8 dut (.x(x), .n(n));
    always @(*) assert (n == x[0] + x[1] + x[2] + x[3] + x[4] + x[5] + x[6] + x[7]);
endmodule
