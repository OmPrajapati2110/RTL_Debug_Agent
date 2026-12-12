`timescale 1ns/1ps
module tb;
    reg clk = 0, rst = 1; reg [3:0] ready = 0; wire [3:0] issue; wire [1:0] issue_id;
    integer errors = 0, i; reg [3:0] seen;
    warp_sched dut (.clk(clk), .rst(rst), .ready(ready), .issue(issue), .issue_id(issue_id));
    always #5 clk = ~clk;
    initial begin
        @(negedge clk); @(negedge clk); rst = 0;
        // each warp alone is issued immediately
        for (i = 0; i < 4; i = i + 1) begin
            ready = 4'b0001 << i; #1;
            if (issue !== ready || issue_id !== i) begin errors = errors + 1; $display("warp %0d alone: issue=%b id=%0d", i, issue, issue_id); end
            @(negedge clk);
        end
        // all warps ready: four cycles issue all four, one at a time
        ready = 4'b1111; seen = 0;
        for (i = 0; i < 4; i = i + 1) begin
            #1;
            if ((issue & (issue - 1)) != 0 || issue == 0) begin errors = errors + 1; $display("cycle %0d: issue=%b not one-hot", i, issue); end
            seen = seen | issue; @(negedge clk);
        end
        if (seen !== 4'b1111) begin errors = errors + 1; $display("all ready: 4 cycles issued only %b", seen); end
        ready = 4'b0000; #1;
        if (issue !== 4'b0000) begin errors = errors + 1; $display("no warp ready but issue=%b", issue); end
    if (errors == 0) $display("TEST PASSED");
    else $display("TEST FAILED: %0d errors", errors);
    $finish;
    end
endmodule
