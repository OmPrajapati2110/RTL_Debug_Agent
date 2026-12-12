`timescale 1ns/1ps
module tb;
    reg clk = 0, rst = 1, issue_valid = 0, wb_valid = 0; reg [2:0] src_a = 0, src_b = 0, dst = 0, wb_reg = 0;
    wire stall; wire [7:0] busy; integer errors = 0;
    scoreboard dut (.clk(clk), .rst(rst), .issue_valid(issue_valid), .src_a(src_a), .src_b(src_b), .dst(dst),
                    .wb_valid(wb_valid), .wb_reg(wb_reg), .stall(stall), .busy(busy));
    always #5 clk = ~clk;
    initial begin
        @(negedge clk); @(negedge clk); rst = 0;
        if (busy !== 8'd0) begin errors = errors + 1; $display("after reset busy=%b", busy); end
        // r1 = r0 + r0: issues and marks r1 busy
        issue_valid = 1; src_a = 0; src_b = 0; dst = 1; #1;
        if (stall) begin errors = errors + 1; $display("independent instruction stalled"); end
        @(negedge clk); issue_valid = 0;
        if (busy !== 8'b0000_0010) begin errors = errors + 1; $display("after issue busy=%b expected r1", busy); end
        // r2 = r1 + r0 must wait for r1
        issue_valid = 1; src_a = 1; src_b = 0; dst = 2; #1;
        if (!stall) begin errors = errors + 1; $display("RAW on r1 did not stall"); end
        @(negedge clk);
        if (busy[2]) begin errors = errors + 1; $display("a stalled instruction marked r2 busy"); end
        issue_valid = 0;
        // r1 writes back, then the dependent instruction issues
        wb_valid = 1; wb_reg = 1; @(negedge clk); wb_valid = 0;
        if (busy !== 8'd0) begin errors = errors + 1; $display("after write-back busy=%b", busy); end
        issue_valid = 1; src_a = 1; src_b = 0; dst = 2; #1;
        if (stall) begin errors = errors + 1; $display("stalled after r1 was written back"); end
        @(negedge clk); issue_valid = 0;
        if (busy !== 8'b0000_0100) begin errors = errors + 1; $display("busy=%b expected r2", busy); end
        wb_valid = 1; wb_reg = 2; @(negedge clk); wb_valid = 0;
        if (busy !== 8'd0) begin errors = errors + 1; $display("busy=%b expected none", busy); end
    if (errors == 0) $display("TEST PASSED");
    else $display("TEST FAILED: %0d errors", errors);
    $finish;
    end
endmodule
