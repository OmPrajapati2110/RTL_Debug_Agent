// Bitwise 2-of-3 majority vote.
module majority3 (
    input  wire [3:0] a, b, c,
    output wire [3:0] y
);
    assign y = (a & b) | (b & c) | (a | c);
endmodule
