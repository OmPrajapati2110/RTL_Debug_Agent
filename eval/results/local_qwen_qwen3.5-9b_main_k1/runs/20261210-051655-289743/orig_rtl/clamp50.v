// Clamp a signed 8-bit value to the range [-50, 50].
module clamp50 (
    input  wire [7:0] a,
    output wire [7:0] y
);
    assign y = (a > 8'd50)  ? 8'sd50 :
               ($signed(a) < -8'sd50) ? -8'sd50 : a;
endmodule
