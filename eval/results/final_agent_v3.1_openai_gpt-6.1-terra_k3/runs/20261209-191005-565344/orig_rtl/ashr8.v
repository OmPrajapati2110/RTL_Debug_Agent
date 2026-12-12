// Arithmetic shift right of a signed 8-bit value (sign bit is copied in).
module ashr8 (
    input  wire [7:0] a,
    input  wire [2:0] s,
    output wire [7:0] y
);
    assign y = a >>> s;
endmodule
