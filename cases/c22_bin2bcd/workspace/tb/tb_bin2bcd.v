`timescale 1ns/1ps
module tb;
    reg [6:0] bin; wire [3:0] hund, tens, ones; integer errors = 0, i;
    bin2bcd dut (.bin(bin), .hund(hund), .tens(tens), .ones(ones));
    initial begin
        for (i = 0; i < 128; i = i + 1) begin
            bin = i; #1;
            if (hund !== i / 100 || tens !== (i / 10) % 10 || ones !== i % 10) begin
                errors = errors + 1; $display("bin=%0d: got %0d%0d%0d", i, hund, tens, ones);
            end
        end
    if (errors == 0) $display("TEST PASSED");
    else $display("TEST FAILED: %0d errors", errors);
    $finish;
    end
endmodule
