`timescale 1ns/1ps
module tb;
    reg clk = 0, rst = 1; wire clk_out; integer errors = 0, i; reg exp;
    clk_div dut (.clk(clk), .rst(rst), .clk_out(clk_out));
    always #5 clk = ~clk;
    initial begin
        @(negedge clk); @(negedge clk); rst = 0; exp = 0;
        for (i = 1; i <= 40; i = i + 1) begin
            @(negedge clk); if (i % 5 == 0) exp = ~exp;
            if (clk_out !== exp) begin errors = errors + 1; $display("cycle %0d: clk_out=%b expected %b", i, clk_out, exp); end
        end
    if (errors == 0) $display("TEST PASSED");
    else $display("TEST FAILED: %0d errors", errors);
    $finish;
    end
endmodule
