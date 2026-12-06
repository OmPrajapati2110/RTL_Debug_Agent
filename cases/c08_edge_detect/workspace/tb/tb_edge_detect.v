`timescale 1ns/1ps
module tb;
    reg clk = 0, rst = 1, sig = 0; wire rise, fall; reg prev_s = 0;
    reg [15:0] pattern = 16'b0011_1001_0110_0011; integer errors = 0, i;
    edge_detect dut (.clk(clk), .rst(rst), .sig(sig), .rise(rise), .fall(fall));
    always #5 clk = ~clk;
    initial begin
        @(negedge clk); @(negedge clk); rst = 0;
        for (i = 15; i >= 0; i = i - 1) begin
            sig = pattern[i]; #2;
            if (rise !== (sig & ~prev_s) || fall !== (~sig & prev_s)) begin errors = errors + 1; $display("i=%0d sig=%b prev=%b: rise=%b fall=%b", 15 - i, sig, prev_s, rise, fall); end
            @(negedge clk); prev_s = sig;
        end
    if (errors == 0) $display("TEST PASSED");
    else $display("TEST FAILED: %0d errors", errors);
    $finish;
    end
endmodule
