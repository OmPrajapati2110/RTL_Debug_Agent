`timescale 1ns/1ps
module tb;
    reg clk = 0, rst = 1, in_valid = 0, out_ready = 1; reg [7:0] in_data = 0;
    wire in_ready, out_valid; wire [7:0] out_data; integer errors = 0, i;
    skid_buffer dut (.clk(clk), .rst(rst), .in_valid(in_valid), .in_data(in_data), .in_ready(in_ready),
                     .out_valid(out_valid), .out_data(out_data), .out_ready(out_ready));
    always #5 clk = ~clk;
    initial begin
        @(negedge clk); @(negedge clk); rst = 0;
        if (!in_ready || out_valid) begin errors = errors + 1; $display("after reset: in_ready=%b out_valid=%b", in_ready, out_valid); end
        // streaming with the sink always ready: one beat per cycle, in order
        for (i = 0; i < 8; i = i + 1) begin
            in_valid = 1; in_data = 8'h10 + i; @(negedge clk);
            if (!out_valid || out_data !== 8'h10 + i) begin errors = errors + 1; $display("stream beat %0d: valid=%b data=%h", i, out_valid, out_data); end
        end
        in_valid = 0; @(negedge clk);
        if (out_valid) begin errors = errors + 1; $display("buffer should be empty"); end
        // backpressure: the sink stalls for 3 cycles; the beat must be held
        in_valid = 1; in_data = 8'hA5; out_ready = 0; @(negedge clk); in_valid = 0;
        for (i = 0; i < 3; i = i + 1) begin
            if (!out_valid || out_data !== 8'hA5) begin errors = errors + 1; $display("stall cycle %0d: valid=%b data=%h", i, out_valid, out_data); end
            @(negedge clk);
        end
        out_ready = 1; @(negedge clk);
        if (out_valid) begin errors = errors + 1; $display("beat should have been taken"); end
    if (errors == 0) $display("TEST PASSED");
    else $display("TEST FAILED: %0d errors", errors);
    $finish;
    end
endmodule
