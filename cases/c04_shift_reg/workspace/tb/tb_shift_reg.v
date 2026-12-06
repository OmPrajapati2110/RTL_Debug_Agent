`timescale 1ns/1ps
module tb;
    reg clk = 0, rst = 1, en = 0, din = 0; wire [7:0] q;
    reg [7:0] exp; reg [11:0] pattern = 12'b1011_0011_1000; integer errors = 0, i;
    shift_reg dut (.clk(clk), .rst(rst), .en(en), .din(din), .q(q));
    always #5 clk = ~clk;
    initial begin
        @(negedge clk); @(negedge clk); rst = 0; en = 1; exp = 0;
        for (i = 11; i >= 0; i = i - 1) begin
            din = pattern[i]; @(negedge clk); exp = {exp[6:0], pattern[i]};
            if (q !== exp) begin errors = errors + 1; $display("after bit %0d: q=%b expected %b", 11 - i, q, exp); end
        end
    if (errors == 0) $display("TEST PASSED");
    else $display("TEST FAILED: %0d errors", errors);
    $finish;
    end
endmodule
