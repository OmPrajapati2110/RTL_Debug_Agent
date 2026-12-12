`timescale 1ns/1ps
module hidden_tb;
    reg  [0:0] issue_valid;
    reg  [2:0] src_a;
    reg  [2:0] src_b;
    reg  [2:0] dst;
    reg  [0:0] wb_valid;
    reg  [2:0] wb_reg;
    wire [0:0] stall_dut, stall_ref;
    wire [7:0] busy_dut, busy_ref;
    integer i, errors = 0;
    reg clk = 0, rst = 1;
    scoreboard dut (.clk(clk), .rst(rst), .issue_valid(issue_valid), .src_a(src_a), .src_b(src_b), .dst(dst), .wb_valid(wb_valid), .wb_reg(wb_reg), .stall(stall_dut), .busy(busy_dut));
    scoreboard_ref refm (.clk(clk), .rst(rst), .issue_valid(issue_valid), .src_a(src_a), .src_b(src_b), .dst(dst), .wb_valid(wb_valid), .wb_reg(wb_reg), .stall(stall_ref), .busy(busy_ref));
    always #5 clk = ~clk;
    initial begin
        issue_valid = 0;
        src_a = 0;
        src_b = 0;
        dst = 0;
        wb_valid = 0;
        wb_reg = 0;
        repeat (3) @(negedge clk);
        rst = 0;
        for (i = 0; i < 3000; i = i + 1) begin
            @(negedge clk);
            rst = (($random & 63) == 0);
            issue_valid = $random;
            src_a = $random;
            src_b = $random;
            dst = $random;
            wb_valid = $random;
            wb_reg = $random;
            #3;
            if ((stall_dut !== stall_ref) || (busy_dut !== busy_ref)) begin
                errors = errors + 1;
                if (errors < 6) $display("mismatch at iter %0d: stall=%h/%h busy=%h/%h", i, stall_dut, stall_ref, busy_dut, busy_ref);
            end
        end
        if (errors == 0) $display("HIDDEN_CHECK_OK");
        else $display("HIDDEN_CHECK_FAIL %0d", errors);
        $finish;
    end
endmodule
