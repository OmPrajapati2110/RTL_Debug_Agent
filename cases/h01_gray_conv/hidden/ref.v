module gray_conv_ref (
    input  wire [3:0] bin_in,
    input  wire [3:0] gray_in,
    output wire [3:0] gray_out,
    output reg  [3:0] bin_out
);
    assign gray_out = bin_in ^ (bin_in >> 1);
    integer i;
    always @* begin
        bin_out[3] = gray_in[3];
        for (i = 2; i >= 0; i = i - 1)
            bin_out[i] = bin_out[i + 1] ^ gray_in[i];
    end
endmodule
