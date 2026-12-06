module abs_diff_ref (
    input  wire [7:0] a, b,
    output wire [7:0] y   // |a - b|
);
    assign y = (a > b) ? (a - b) : (b - a);
endmodule
