`timescale 1ns/1ps
module tb;
    reg clk = 0, rst = 1, in_valid = 0, out_ready = 0; reg [7:0] in_data = 0;
    wire out_valid, in_ready; wire [7:0] out_data; integer errors = 0;
    pipe_reg dut (.clk(clk), .rst(rst), .in_valid(in_valid), .in_data(in_data), .out_ready(out_ready),
                  .out_valid(out_valid), .out_data(out_data), .in_ready(in_ready));
    always #5 clk = ~clk;
    initial begin
        @(negedge clk); @(negedge clk); rst = 0;
        out_ready = 0;
        if (!in_ready) begin errors = errors + 1; $display("empty register must be ready (in_ready=0)"); end
        in_valid = 1; in_data = 8'h5A; @(negedge clk); in_valid = 0;
        if (!out_valid || out_data !== 8'h5A) begin errors = errors + 1; $display("load into empty register failed: valid=%b data=%h", out_valid, out_data); end
        @(negedge clk);
        if (!out_valid || out_data !== 8'h5A) begin errors = errors + 1; $display("data not held while stalled"); end
        out_ready = 1; in_valid = 1; in_data = 8'h3C; @(negedge clk); in_valid = 0;
        if (!out_valid || out_data !== 8'h3C) begin errors = errors + 1; $display("pass-through failed: data=%h", out_data); end
        @(negedge clk);
        if (out_valid) begin errors = errors + 1; $display("register should be empty"); end
    if (errors == 0) $display("TEST PASSED");
    else $display("TEST FAILED: %0d errors", errors);
    $finish;
    end
endmodule
