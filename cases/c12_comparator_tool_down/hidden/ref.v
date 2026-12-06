module cmp8_ref (
    input  wire [7:0] a, b,
    output wire eq, gt, lt
);
    assign eq = (a == b);
    assign gt = (a >  b);
    assign lt = (a <  b);
endmodule
