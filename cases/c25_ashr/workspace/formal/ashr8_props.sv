module ashr8_props (input [7:0] a, input [2:0] s);
    wire [7:0] y;
    ashr8 dut (.a(a), .s(s), .y(y));
    always @(*) assert (y == (a[7] ? ~((~a) >> s) : (a >> s)));
endmodule
