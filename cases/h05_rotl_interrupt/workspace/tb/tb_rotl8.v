`timescale 1ns/1ps
module tb;
    reg [7:0] a; reg [2:0] s; wire [7:0] y; reg [15:0] t; integer errors = 0, i;
    rotl8 dut (.a(a), .s(s), .y(y));
    initial begin
        for (i = 0; i < 64; i = i + 1) begin
            a = 8'b1001_0110 ^ i; s = i[2:0]; #1; t = {a, a} << s;
            if (y !== t[15:8]) begin errors = errors + 1; $display("a=%b s=%0d: y=%b expected %b", a, s, y, t[15:8]); end
        end
    if (errors == 0) $display("TEST PASSED");
    else $display("TEST FAILED: %0d errors", errors);
    $finish;
    end
endmodule
