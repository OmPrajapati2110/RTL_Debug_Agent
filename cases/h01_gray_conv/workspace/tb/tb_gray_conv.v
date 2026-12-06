`timescale 1ns/1ps
module tb;
    reg [3:0] bin_in, gray_in; wire [3:0] gray_out, bin_out; integer errors = 0, i;
    gray_conv dut (.bin_in(bin_in), .gray_in(gray_in), .gray_out(gray_out), .bin_out(bin_out));
    initial begin
        for (i = 0; i < 16; i = i + 1) begin
            bin_in = i; #1; gray_in = gray_out; #1;
            if (gray_out !== (bin_in ^ (bin_in >> 1))) begin errors = errors + 1; $display("bin %b -> gray %b", bin_in, gray_out); end
            if (bin_out !== bin_in) begin errors = errors + 1; $display("gray %b -> bin %b expected %b", gray_in, bin_out, bin_in); end
        end
    if (errors == 0) $display("TEST PASSED");
    else $display("TEST FAILED: %0d errors", errors);
    $finish;
    end
endmodule
