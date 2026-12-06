// Bitwise 2-of-3 majority vote.
module majority3_ref (
    input  wire [3:0] a, b, c,
    output wire [3:0] y
);
    assign y = (a & b) | (b & c) | (a & c);
endmodule
