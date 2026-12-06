`timescale 1ns/1ps
module hidden_tb;
    reg  [0:0] en;
    reg  [0:0] mode;
    reg  [7:0] din;
    wire [7:0] acc_dut, acc_ref;
    integer i, errors = 0;
    reg clk = 0, rst = 1;
    acc_unit dut (.clk(clk), .rst(rst), .en(en), .mode(mode), .din(din), .acc(acc_dut));
    acc_unit_ref refm (.clk(clk), .rst(rst), .en(en), .mode(mode), .din(din), .acc(acc_ref));
    always #5 clk = ~clk;
    initial begin
        en = 0;
        mode = 0;
        din = 0;
        repeat (3) @(negedge clk);
        rst = 0;
        for (i = 0; i < 3000; i = i + 1) begin
            @(negedge clk);
            rst = (($random & 63) == 0);
            en = $random;
            mode = $random;
            din = $random;
            #3;
            if ((acc_dut !== acc_ref)) begin
                errors = errors + 1;
                if (errors < 6) $display("mismatch at iter %0d: acc=%h/%h", i, acc_dut, acc_ref);
            end
        end
        if (errors == 0) $display("HIDDEN_CHECK_OK");
        else $display("HIDDEN_CHECK_FAIL %0d", errors);
        $finish;
    end
endmodule
