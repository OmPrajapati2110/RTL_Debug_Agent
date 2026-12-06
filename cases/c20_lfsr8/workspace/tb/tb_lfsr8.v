`timescale 1ns/1ps
module tb;
    reg clk = 0, rst = 1, en = 0; wire [7:0] q; reg [7:0] exp; integer errors = 0, i;
    lfsr8 dut (.clk(clk), .rst(rst), .en(en), .q(q));
    always #5 clk = ~clk;
    initial begin
        @(negedge clk); @(negedge clk); rst = 0; en = 1; exp = 8'h01;
        for (i = 0; i < 40; i = i + 1) begin
            if (q !== exp) begin errors = errors + 1; $display("step %0d: q=%h expected %h", i, q, exp); end
            @(negedge clk); exp = {exp[6:0], exp[7] ^ exp[5] ^ exp[4] ^ exp[3]};
        end
    if (errors == 0) $display("TEST PASSED");
    else $display("TEST FAILED: %0d errors", errors);
    $finish;
    end
endmodule
