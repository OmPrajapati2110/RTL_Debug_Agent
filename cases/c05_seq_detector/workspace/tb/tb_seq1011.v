`timescale 1ns/1ps
module tb;
    reg clk = 0, rst = 1, x = 0; wire detect;
    // stream and the cycles where detect must be 1
    reg [12:0] stream = 13'b1011011_101011;  // sent MSB first
    reg [12:0] expect_det = 13'b0001001_000001;
    integer errors = 0, i;
    seq1011 dut (.clk(clk), .rst(rst), .x(x), .detect(detect));
    always #5 clk = ~clk;
    initial begin
        @(negedge clk); @(negedge clk); rst = 0;
        for (i = 12; i >= 0; i = i - 1) begin
            x = stream[i]; #2;
            if (detect !== expect_det[i]) begin errors = errors + 1; $display("bit %0d (x=%b): detect=%b expected %b", 12 - i, x, detect, expect_det[i]); end
            @(negedge clk);
        end
    if (errors == 0) $display("TEST PASSED");
    else $display("TEST FAILED: %0d errors", errors);
    $finish;
    end
endmodule
