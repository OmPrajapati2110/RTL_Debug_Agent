`timescale 1ns/1ps
module tb;
    reg clk = 0, rst = 1; wire [3:0] q; reg [3:0] exp; integer errors = 0, i;
    johnson4 dut (.clk(clk), .rst(rst), .q(q));
    always #5 clk = ~clk;
    initial begin
        @(negedge clk); @(negedge clk); rst = 0; exp = 0;
        for (i = 0; i < 16; i = i + 1) begin
            @(negedge clk); exp = {exp[2:0], ~exp[3]};
            if (q !== exp) begin errors = errors + 1; $display("cycle %0d: q=%b expected %b", i, q, exp); end
        end
    if (errors == 0) $display("TEST PASSED");
    else $display("TEST FAILED: %0d errors", errors);
    $finish;
    end
endmodule
