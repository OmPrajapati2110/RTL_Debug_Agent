`timescale 1ns/1ps
module tb;
    reg clk = 0, rst = 1, en = 0, mode = 0; reg [7:0] din = 0; wire [7:0] acc; reg [7:0] exp = 0;
    integer errors = 0, i;
    acc_unit dut (.clk(clk), .rst(rst), .en(en), .mode(mode), .din(din), .acc(acc));
    always #5 clk = ~clk;
    initial begin
        @(negedge clk); @(negedge clk); rst = 0; en = 1;
        for (i = 0; i < 24; i = i + 1) begin
            mode = (i % 3 == 2); din = 5 + i;
            @(negedge clk); exp = mode ? exp - (5 + i) : exp + (5 + i);
            if (acc !== exp) begin errors = errors + 1; $display("step %0d mode=%b din=%0d: acc=%0d expected %0d", i, mode, din, acc, exp); end
        end
    if (errors == 0) $display("TEST PASSED");
    else $display("TEST FAILED: %0d errors", errors);
    $finish;
    end
endmodule
