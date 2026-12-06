module rotl8_props (input [7:0] a, input [2:0] s);
    wire [7:0] y;
    rotl8 dut (.a(a), .s(s), .y(y));
    wire [15:0] t = {a, a} << s;
    always @(*) assert (y == t[15:8]);
endmodule
