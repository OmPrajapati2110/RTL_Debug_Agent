`timescale 1ns/1ps
module hidden_tb;
    reg  [0:0] start;
    wire [0:0] busy_dut, busy_ref;
    integer i, errors = 0;
    reg clk = 0, rst = 1;
    oneshot5 dut (.clk(clk), .rst(rst), .start(start), .busy(busy_dut));
    oneshot5_ref refm (.clk(clk), .rst(rst), .start(start), .busy(busy_ref));
    always #5 clk = ~clk;
    initial begin
        start = 0;
        repeat (3) @(negedge clk);
        rst = 0;
        for (i = 0; i < 3000; i = i + 1) begin
            @(negedge clk);
            rst = (($random & 63) == 0);
            start = $random;
            #3;
            if ((busy_dut !== busy_ref)) begin
                errors = errors + 1;
                if (errors < 6) $display("mismatch at iter %0d: busy=%h/%h", i, busy_dut, busy_ref);
            end
        end
        if (errors == 0) $display("HIDDEN_CHECK_OK");
        else $display("HIDDEN_CHECK_FAIL %0d", errors);
        $finish;
    end
endmodule
