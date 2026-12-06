`timescale 1ns/1ps
module tb;
    reg [3:0] a, b; wire [7:0] p; integer errors = 0, i;
    mult4 dut (.a(a), .b(b), .p(p));
    initial begin
        for (i = 0; i < 256; i = i + 5) begin
            {a, b} = i; #1;
            if (p !== a * b) begin errors = errors + 1; $display("%0d * %0d: p=%0d expected %0d", a, b, p, a * b); end
        end
    if (errors == 0) $display("TEST PASSED");
    else $display("TEST FAILED: %0d errors", errors);
    $finish;
    end
endmodule
