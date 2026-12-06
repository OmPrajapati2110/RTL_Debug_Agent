`timescale 1ns/1ps
module tb;
    reg [7:0] a, b; wire [7:0] y; integer errors = 0, i; reg [7:0] exp;
    abs_diff dut (.a(a), .b(b), .y(y));
    initial begin
        for (i = 0; i < 40; i = i + 1) begin
            a = i * 11; b = 200 - i * 5; #1; exp = (a > b) ? a - b : b - a;
            if (y !== exp) begin errors = errors + 1; $display("a=%0d b=%0d: y=%0d expected %0d", a, b, y, exp); end
        end
    if (errors == 0) $display("TEST PASSED");
    else $display("TEST FAILED: %0d errors", errors);
    $finish;
    end
endmodule
