// sext = 1: sign-extend the 8-bit value; sext = 0: zero-extend.
module extend16_ref (
    input  wire [7:0]  a,
    input  wire        sext,
    output wire [15:0] y
);
    assign y = sext ? {{8{a[7]}}, a} : {8'd0, a};
endmodule
