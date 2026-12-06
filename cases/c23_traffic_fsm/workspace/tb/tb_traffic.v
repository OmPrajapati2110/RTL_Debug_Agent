`timescale 1ns/1ps
module tb;
    reg clk = 0, rst = 1, tick = 0; wire [1:0] light; reg [1:0] exp; integer errors = 0, i;
    traffic dut (.clk(clk), .rst(rst), .tick(tick), .light(light));
    always #5 clk = ~clk;
    initial begin
        @(negedge clk); @(negedge clk); rst = 0; exp = 2;
        for (i = 0; i < 24; i = i + 1) begin
            tick = (i % 3 != 1);
            @(negedge clk);
            if (tick) exp = (exp == 0) ? 1 : (exp == 1) ? 2 : 0;
            if (light !== exp) begin errors = errors + 1; $display("cycle %0d: light=%0d expected %0d", i, light, exp); end
        end
    if (errors == 0) $display("TEST PASSED");
    else $display("TEST FAILED: %0d errors", errors);
    $finish;
    end
endmodule
