`timescale 1ns/1ps
module hidden_tb;
    reg  [3:0] bin_in;
    reg  [3:0] gray_in;
    wire [3:0] gray_out_dut, gray_out_ref;
    wire [3:0] bin_out_dut, bin_out_ref;
    integer i, errors = 0;
    gray_conv dut (.bin_in(bin_in), .gray_in(gray_in), .gray_out(gray_out_dut), .bin_out(bin_out_dut));
    gray_conv_ref refm (.bin_in(bin_in), .gray_in(gray_in), .gray_out(gray_out_ref), .bin_out(bin_out_ref));
    initial begin
        for (i = 0; i < 256; i = i + 1) begin
            {bin_in, gray_in} = i;
            #1;
            if ((gray_out_dut !== gray_out_ref) || (bin_out_dut !== bin_out_ref)) begin
                errors = errors + 1;
                if (errors < 6) $display("mismatch at iter %0d: gray_out=%h/%h bin_out=%h/%h", i, gray_out_dut, gray_out_ref, bin_out_dut, bin_out_ref);
            end
        end
        if (errors == 0) $display("HIDDEN_CHECK_OK");
        else $display("HIDDEN_CHECK_FAIL %0d", errors);
        $finish;
    end
endmodule
