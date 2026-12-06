module parity_gen (
    input  wire [7:0] data,
    output wire       p
);
    assign p = ^data;
endmodule
