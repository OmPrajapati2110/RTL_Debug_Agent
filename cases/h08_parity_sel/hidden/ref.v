// p makes the total number of ones (data plus p) even when odd = 0, or odd when odd = 1.
module parity_sel_ref (
    input  wire [7:0] data,
    input  wire       odd,
    output wire       p
);
    assign p = odd ? ~^data : ^data;
endmodule
