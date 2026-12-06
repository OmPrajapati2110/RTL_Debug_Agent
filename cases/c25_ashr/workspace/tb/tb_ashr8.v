`timescale 1ns/1ps
module tb;
    reg [7:0] a; reg [2:0] s; wire [7:0] y; integer errors = 0, i; reg signed [7:0] sa, e;
    ashr8 dut (.a(a), .s(s), .y(y));
    initial begin
        for (i = 0; i < 256; i = i + 3) begin
            a = i; s = i % 8; sa = a; e = sa >>> s; #1;
            if (y !== e) begin errors = errors + 1; $display("a=%0d s=%0d: y=%0d expected %0d", sa, s, $signed(y), e); end
        end
    if (errors == 0) $display("TEST PASSED");
    else $display("TEST FAILED: %0d errors", errors);
    $finish;
    end
endmodule
