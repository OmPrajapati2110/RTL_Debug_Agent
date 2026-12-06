`timescale 1ns/1ps
module tb;
    reg clk = 0, rst = 1, en = 0; wire [3:0] g; reg [3:0] b; integer errors = 0, i;
    gray_cnt4 dut (.clk(clk), .rst(rst), .en(en), .g(g));
    always #5 clk = ~clk;
    initial begin
        @(negedge clk); @(negedge clk); rst = 0; en = 1; b = 0;
        for (i = 0; i < 20; i = i + 1) begin
            if (g !== (b ^ (b >> 1))) begin errors = errors + 1; $display("step %0d: g=%b expected %b", i, g, b ^ (b >> 1)); end
            @(negedge clk); b = b + 1;
        end
    if (errors == 0) $display("TEST PASSED");
    else $display("TEST FAILED: %0d errors", errors);
    $finish;
    end
endmodule
