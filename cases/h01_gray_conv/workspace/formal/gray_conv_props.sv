module gray_conv_props (input [3:0] bin_in, input [3:0] gray_in);
    wire [3:0] gray_out, bin_out;
    gray_conv dut (.bin_in(bin_in), .gray_in(gray_in), .gray_out(gray_out), .bin_out(bin_out));
    always @(*) begin
        assert (gray_out == (bin_in ^ (bin_in >> 1)));
        assert ((bin_out ^ (bin_out >> 1)) == gray_in);   // bin_out converts back to gray_in
    end
endmodule
