module majority3_props (input [3:0] a, b, c);
    wire [3:0] y;
    majority3 dut (.a(a), .b(b), .c(c), .y(y));
    integer i;
    always @(*) for (i = 0; i < 4; i = i + 1)
        assert (y[i] == ((a[i] + b[i] + c[i]) >= 2));          // 2-of-3 vote, bit by bit
endmodule
