`timescale 1ns/1ps
module hidden_tb;
    reg  [0:0] din;
    reg  [0:0] en;
    wire [7:0] q_dut, q_ref;
    integer i, errors = 0;
    reg clk = 0, rst = 1;
    shift_reg dut (.clk(clk), .rst(rst), .din(din), .en(en), .q(q_dut));
    shift_reg_ref refm (.clk(clk), .rst(rst), .din(din), .en(en), .q(q_ref));
    always #5 clk = ~clk;
    initial begin
        din = 0;
        en = 0;
        repeat (3) @(negedge clk);
        rst = 0;
        for (i = 0; i < 3000; i = i + 1) begin
            @(negedge clk);
            rst = (($random & 63) == 0);
            din = $random;
            en = $random;
            #3;
            if ((q_dut !== q_ref)) begin
                errors = errors + 1;
                if (errors < 6) $display("mismatch at iter %0d: q=%h/%h", i, q_dut, q_ref);
            end
        end
        if (errors == 0) $display("HIDDEN_CHECK_OK");
        else $display("HIDDEN_CHECK_FAIL %0d", errors);
        $finish;
    end
endmodule
