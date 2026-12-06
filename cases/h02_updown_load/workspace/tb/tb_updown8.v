`timescale 1ns/1ps
module tb;
    reg clk = 0, rst = 1, load = 0, en = 0, up = 1; reg [7:0] din = 0; wire [7:0] q; reg [7:0] exp = 0;
    integer errors = 0, i;
    updown8 dut (.clk(clk), .rst(rst), .load(load), .en(en), .up(up), .din(din), .q(q));
    always #5 clk = ~clk;
    initial begin
        @(negedge clk); @(negedge clk); rst = 0;
        for (i = 0; i < 30; i = i + 1) begin
            load = (i % 7 == 3); en = (i % 4 != 0); up = (i < 15); din = 8'd100 + i;
            @(negedge clk);
            if (load) exp = din; else if (en) exp = up ? exp + 1 : exp - 1;
            if (q !== exp) begin errors = errors + 1; $display("step %0d load=%b en=%b up=%b: q=%0d expected %0d", i, load, en, up, q, exp); end
        end
    if (errors == 0) $display("TEST PASSED");
    else $display("TEST FAILED: %0d errors", errors);
    $finish;
    end
endmodule
