`timescale 1ns/1ps
module tb;
    reg [7:0] a, b; wire [7:0] y; integer errors = 0, i; reg [8:0] s;
    sat_add dut (.a(a), .b(b), .y(y));
    initial begin
        for (i = 0; i < 50; i = i + 1) begin
            a = i * 13; b = i * 7 + 60; #1; s = a + b;
            if (y !== (s[8] ? 8'hFF : s[7:0])) begin errors = errors + 1; $display("%0d+%0d: y=%0d", a, b, y); end
        end
    if (errors == 0) $display("TEST PASSED");
    else $display("TEST FAILED: %0d errors", errors);
    $finish;
    end
endmodule
