module rotl8_ref (
    input  wire [7:0] a,
    input  wire [2:0] s,
    output wire [7:0] y
);
    assign y = (a << s) | (a >> (4'd8 - s));
endmodule
