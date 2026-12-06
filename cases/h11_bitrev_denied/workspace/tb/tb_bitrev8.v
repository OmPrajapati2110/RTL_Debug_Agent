`timescale 1ns/1ps
module tb;
    reg [7:0] a; wire [7:0] y; integer errors = 0, i, j;
    bitrev8 dut (.a(a), .y(y));
    initial begin
        for (i = 0; i < 256; i = i + 1) begin
            a = i; #1;
            for (j = 0; j < 8; j = j + 1)
                if (y[j] !== a[7 - j]) begin errors = errors + 1; if (errors < 6) $display("a=%b: y=%b", a, y); end
        end
    if (errors == 0) $display("TEST PASSED");
    else $display("TEST FAILED: %0d errors", errors);
    $finish;
    end
endmodule
