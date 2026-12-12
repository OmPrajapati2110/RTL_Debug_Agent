`timescale 1ns/1ps
module tb;
    reg clk = 0, rst = 1, in_valid = 0, out_ready = 0; reg [7:0] in_data = 0;
    wire in_ready, out_valid; wire [7:0] out_data; wire [3:0] count; integer errors = 0, i;
    fifo8 dut (.clk(clk), .rst(rst), .in_valid(in_valid), .in_data(in_data), .in_ready(in_ready),
               .out_valid(out_valid), .out_data(out_data), .out_ready(out_ready), .count(count));
    always #5 clk = ~clk;
    initial begin
        @(negedge clk); @(negedge clk); rst = 0;
        // fill with the sink stalled
        in_valid = 1;
        for (i = 0; i < 8; i = i + 1) begin in_data = 8'h40 + i; @(negedge clk); end
        in_valid = 0;
        if (count !== 4'd8 || in_ready) begin errors = errors + 1; $display("full: count=%0d in_ready=%b", count, in_ready); end
        // drain in order
        out_ready = 1;
        for (i = 0; i < 8; i = i + 1) begin
            if (!out_valid || out_data !== 8'h40 + i) begin errors = errors + 1; $display("drain %0d: valid=%b data=%h", i, out_valid, out_data); end
            @(negedge clk);
        end
        if (out_valid || count !== 4'd0) begin errors = errors + 1; $display("should be empty: count=%0d", count); end
        // streaming: one word in and one out every cycle
        in_valid = 1;
        for (i = 0; i < 10; i = i + 1) begin
            in_data = 8'h80 + i; @(negedge clk);
            if (!out_valid || out_data !== 8'h80 + i) begin errors = errors + 1; $display("stream %0d: valid=%b data=%h", i, out_valid, out_data); end
        end
        in_valid = 0; @(negedge clk);
        if (out_valid) begin errors = errors + 1; $display("should be empty after streaming"); end
    if (errors == 0) $display("TEST PASSED");
    else $display("TEST FAILED: %0d errors", errors);
    $finish;
    end
endmodule
