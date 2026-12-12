`timescale 1ns/1ps
module hidden_tb;
    reg  [3:0] ready;
    wire [3:0] issue_dut, issue_ref;
    wire [1:0] issue_id_dut, issue_id_ref;
    integer i, errors = 0;
    reg clk = 0, rst = 1;
    warp_sched dut (.clk(clk), .rst(rst), .ready(ready), .issue(issue_dut), .issue_id(issue_id_dut));
    warp_sched_ref refm (.clk(clk), .rst(rst), .ready(ready), .issue(issue_ref), .issue_id(issue_id_ref));
    always #5 clk = ~clk;
    initial begin
        ready = 0;
        repeat (3) @(negedge clk);
        rst = 0;
        for (i = 0; i < 3000; i = i + 1) begin
            @(negedge clk);
            rst = (($random & 63) == 0);
            ready = $random;
            #3;
            if ((issue_dut !== issue_ref) || ((issue_ref != 0) && (issue_id_dut !== issue_id_ref))) begin
                errors = errors + 1;
                if (errors < 6) $display("mismatch at iter %0d: issue=%h/%h issue_id=%h/%h", i, issue_dut, issue_ref, issue_id_dut, issue_id_ref);
            end
        end
        if (errors == 0) $display("HIDDEN_CHECK_OK");
        else $display("HIDDEN_CHECK_FAIL %0d", errors);
        $finish;
    end
endmodule
