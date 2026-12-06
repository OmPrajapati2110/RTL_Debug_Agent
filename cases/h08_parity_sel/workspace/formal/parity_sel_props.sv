module parity_sel_props (input [7:0] data, input odd);
    wire p;
    parity_sel dut (.data(data), .odd(odd), .p(p));
    always @(*) assert ((^{data, p}) == odd);   // total parity of data plus p equals the selected kind
endmodule
