module abs_diff (
    input  wire [7:0] a, b,
    output wire [7:0] y   // |a - b|
);
    assign y = (a > b) ? (b - a) : (a - b);
endmodule
