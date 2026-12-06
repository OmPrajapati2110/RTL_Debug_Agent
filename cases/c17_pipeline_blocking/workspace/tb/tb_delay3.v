`timescale 1ns/1ps
module tb;
    reg clk = 0, rst = 1; reg [7:0] d = 0; wire [7:0] q; reg [7:0] hist [0:31]; integer errors = 0, i;
    delay3 dut (.clk(clk), .rst(rst), .d(d), .q(q));
    always #5 clk = ~clk;
    initial begin
        @(negedge clk); @(negedge clk); rst = 0;
        for (i = 0; i < 20; i = i + 1) begin
            d = 8'd10 + i * 7; hist[i] = d; @(negedge clk);
            if (i >= 2 && q !== hist[i - 2]) begin errors = errors + 1; $display("cycle %0d: q=%0d expected %0d", i, q, hist[i - 2]); end
        end
    if (errors == 0) $display("TEST PASSED");
    else $display("TEST FAILED: %0d errors", errors);
    $finish;
    end
endmodule
