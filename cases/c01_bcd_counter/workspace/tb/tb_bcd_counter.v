`timescale 1ns/1ps
module tb;
    reg clk = 0, rst = 1, en = 0;
    wire [3:0] q; wire carry;
    integer errors = 0, i; reg [3:0] exp;
    bcd_counter dut (.clk(clk), .rst(rst), .en(en), .q(q), .carry(carry));
    always #5 clk = ~clk;
    initial begin
        @(negedge clk); @(negedge clk); rst = 0; en = 1; exp = 0;
        for (i = 0; i < 25; i = i + 1) begin
            if (q !== exp) begin errors = errors + 1; $display("cycle %0d: q=%0d expected %0d", i, q, exp); end
            if (carry !== (exp == 9)) begin errors = errors + 1; $display("cycle %0d: carry=%b expected %b", i, carry, exp == 9); end
            @(negedge clk); exp = (exp == 9) ? 0 : exp + 1;
        end
    if (errors == 0) $display("TEST PASSED");
    else $display("TEST FAILED: %0d errors", errors);
    $finish;
    end
endmodule
