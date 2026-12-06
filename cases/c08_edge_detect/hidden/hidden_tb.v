`timescale 1ns/1ps
module hidden_tb;
    reg  [0:0] sig;
    wire [0:0] rise_dut, rise_ref;
    wire [0:0] fall_dut, fall_ref;
    integer i, errors = 0;
    reg clk = 0, rst = 1;
    edge_detect dut (.clk(clk), .rst(rst), .sig(sig), .rise(rise_dut), .fall(fall_dut));
    edge_detect_ref refm (.clk(clk), .rst(rst), .sig(sig), .rise(rise_ref), .fall(fall_ref));
    always #5 clk = ~clk;
    initial begin
        sig = 0;
        repeat (3) @(negedge clk);
        rst = 0;
        for (i = 0; i < 3000; i = i + 1) begin
            @(negedge clk);
            rst = (($random & 63) == 0);
            sig = $random;
            #3;
            if ((rise_dut !== rise_ref) || (fall_dut !== fall_ref)) begin
                errors = errors + 1;
                if (errors < 6) $display("mismatch at iter %0d: rise=%h/%h fall=%h/%h", i, rise_dut, rise_ref, fall_dut, fall_ref);
            end
        end
        if (errors == 0) $display("HIDDEN_CHECK_OK");
        else $display("HIDDEN_CHECK_FAIL %0d", errors);
        $finish;
    end
endmodule
