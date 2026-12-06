`timescale 1ns/1ps
module tb;
    reg clk = 0, rst = 1, en = 0; wire [3:0] q; reg [3:0] exp; integer errors = 0, i;
    mod12 dut (.clk(clk), .rst(rst), .en(en), .q(q));
    always #5 clk = ~clk;
    initial begin
        @(negedge clk); @(negedge clk); rst = 0; en = 1; exp = 0;
        for (i = 0; i < 30; i = i + 1) begin
            if (q !== exp) begin errors = errors + 1; $display("cycle %0d: q=%0d expected %0d", i, q, exp); end
            @(negedge clk); exp = (exp == 11) ? 0 : exp + 1;
        end
    if (errors == 0) $display("TEST PASSED");
    else $display("TEST FAILED: %0d errors", errors);
    $finish;
    end
endmodule
