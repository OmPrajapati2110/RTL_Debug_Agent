// Clamp a signed 8-bit value to the range [-50, 50].
module clamp50_ref (
    input  wire [7:0] a,
    output wire [7:0] y
);
    assign y = ($signed(a) > 8'sd50)  ? 8'sd50 :
               ($signed(a) < -8'sd50) ? -8'sd50 : a;
endmodule
