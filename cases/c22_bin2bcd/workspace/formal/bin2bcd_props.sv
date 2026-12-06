module bin2bcd_props (input [6:0] bin);
    wire [3:0] hund, tens, ones;
    bin2bcd dut (.bin(bin), .hund(hund), .tens(tens), .ones(ones));
    always @(*) begin
        assert (ones <= 4'd9);
        assert (tens <= 4'd9);
        assert (hund * 100 + tens * 10 + ones == bin);   // the digits spell the input value
    end
endmodule
