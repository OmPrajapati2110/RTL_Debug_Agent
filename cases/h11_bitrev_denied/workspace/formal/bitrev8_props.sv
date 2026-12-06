module bitrev8_props (input [7:0] a);
    wire [7:0] y;
    bitrev8 dut (.a(a), .y(y));
    integer j;
    always @(*) for (j = 0; j < 8; j = j + 1) assert (y[j] == a[7 - j]);
endmodule
