`timescale 1ns/1ps
module hidden_tb;
    reg  [0:0] tick;
    wire [1:0] light_dut, light_ref;
    integer i, errors = 0;
    reg clk = 0, rst = 1;
    traffic dut (.clk(clk), .rst(rst), .tick(tick), .light(light_dut));
    traffic_ref refm (.clk(clk), .rst(rst), .tick(tick), .light(light_ref));
    always #5 clk = ~clk;
    initial begin
        tick = 0;
        repeat (3) @(negedge clk);
        rst = 0;
        for (i = 0; i < 3000; i = i + 1) begin
            @(negedge clk);
            rst = (($random & 63) == 0);
            tick = $random;
            #3;
            if ((light_dut !== light_ref)) begin
                errors = errors + 1;
                if (errors < 6) $display("mismatch at iter %0d: light=%h/%h", i, light_dut, light_ref);
            end
        end
        if (errors == 0) $display("HIDDEN_CHECK_OK");
        else $display("HIDDEN_CHECK_FAIL %0d", errors);
        $finish;
    end
endmodule
