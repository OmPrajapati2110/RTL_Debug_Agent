// mode 0: y = a + b, mode 1: y = a - b (two's complement)
module add_sub (
    input  wire [7:0] a, b,
    input  wire       mode,
    output wire [7:0] y
);
    assign y = mode ? (a + ~b) : (a + b);
endmodule
