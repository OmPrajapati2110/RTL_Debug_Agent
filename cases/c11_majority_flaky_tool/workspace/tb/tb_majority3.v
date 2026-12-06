`timescale 1ns/1ps
module tb;
    reg [3:0] a, b, c; wire [3:0] y; integer errors = 0, i; reg [3:0] exp;
    majority3 dut (.a(a), .b(b), .c(c), .y(y));
    initial begin
        for (i = 0; i < 64; i = i + 1) begin
            a = i * 5; b = i * 3 + 1; c = i ^ 4'b1010; #1;
            exp = (a & b) | (b & c) | (a & c);
            if (y !== exp) begin errors = errors + 1; $display("a=%b b=%b c=%b: y=%b expected %b", a, b, c, y, exp); end
        end
    if (errors == 0) $display("TEST PASSED");
    else $display("TEST FAILED: %0d errors", errors);
    $finish;
    end
endmodule
