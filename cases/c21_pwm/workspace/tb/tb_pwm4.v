`timescale 1ns/1ps
module tb;
    reg clk = 0, rst = 1; reg [3:0] duty = 0; wire out; wire [3:0] phase; integer errors = 0, i, d, highs;
    pwm4 dut (.clk(clk), .rst(rst), .duty(duty), .out(out), .phase(phase));
    always #5 clk = ~clk;
    initial begin
        for (d = 0; d < 16; d = d + 5) begin
            rst = 1; duty = d; @(negedge clk); @(negedge clk); rst = 0; highs = 0;
            for (i = 0; i < 16; i = i + 1) begin highs = highs + out; @(negedge clk); end
            if (highs !== d) begin errors = errors + 1; $display("duty=%0d: out high %0d cycles of 16, expected %0d", d, highs, d); end
        end
    if (errors == 0) $display("TEST PASSED");
    else $display("TEST FAILED: %0d errors", errors);
    $finish;
    end
endmodule
