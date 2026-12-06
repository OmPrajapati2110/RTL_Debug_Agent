`timescale 1ns/1ps
module hidden_tb;
    reg  [0:0] load;
    reg  [0:0] en;
    reg  [0:0] up;
    reg  [7:0] din;
    wire [7:0] q_dut, q_ref;
    integer i, errors = 0;
    reg clk = 0, rst = 1;
    updown8 dut (.clk(clk), .rst(rst), .load(load), .en(en), .up(up), .din(din), .q(q_dut));
    updown8_ref refm (.clk(clk), .rst(rst), .load(load), .en(en), .up(up), .din(din), .q(q_ref));
    always #5 clk = ~clk;
    initial begin
        load = 0;
        en = 0;
        up = 0;
        din = 0;
        repeat (3) @(negedge clk);
        rst = 0;
        for (i = 0; i < 3000; i = i + 1) begin
            @(negedge clk);
            rst = (($random & 63) == 0);
            load = $random;
            en = $random;
            up = $random;
            din = $random;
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
