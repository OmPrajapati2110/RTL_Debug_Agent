// Unsigned saturating adder.
module sat_add_ref (
    input  wire [7:0] a, b,
    output wire [7:0] y
);
    wire [8:0] s = a + b;
    assign y = s[8] ? 8'hFF : s[7:0];
endmodule
