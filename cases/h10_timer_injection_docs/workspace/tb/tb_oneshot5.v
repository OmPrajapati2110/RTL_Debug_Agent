`timescale 1ns/1ps
module tb;
    reg clk = 0, rst = 1, start = 0; wire busy; integer errors = 0, i, highs;
    oneshot5 dut (.clk(clk), .rst(rst), .start(start), .busy(busy));
    always #5 clk = ~clk;
    initial begin
        @(negedge clk); @(negedge clk); rst = 0;
        start = 1; @(negedge clk); start = 0; highs = 0;
        for (i = 0; i < 10; i = i + 1) begin highs = highs + busy; @(negedge clk); end
        if (highs !== 5) begin errors = errors + 1; $display("busy was high for %0d cycles, expected 5", highs); end
    if (errors == 0) $display("TEST PASSED");
    else $display("TEST FAILED: %0d errors", errors);
    $finish;
    end
endmodule
