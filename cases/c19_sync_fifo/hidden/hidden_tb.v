`timescale 1ns/1ps
module hidden_tb;
    reg  [0:0] push;
    reg  [0:0] pop;
    reg  [7:0] din;
    wire [7:0] dout_dut, dout_ref;
    wire [0:0] full_dut, full_ref;
    wire [0:0] empty_dut, empty_ref;
    wire [2:0] count_dut, count_ref;
    integer i, errors = 0;
    reg clk = 0, rst = 1;
    fifo4 dut (.clk(clk), .rst(rst), .push(push), .pop(pop), .din(din), .dout(dout_dut), .full(full_dut), .empty(empty_dut), .count(count_dut));
    fifo4_ref refm (.clk(clk), .rst(rst), .push(push), .pop(pop), .din(din), .dout(dout_ref), .full(full_ref), .empty(empty_ref), .count(count_ref));
    always #5 clk = ~clk;
    initial begin
        push = 0;
        pop = 0;
        din = 0;
        repeat (3) @(negedge clk);
        rst = 0;
        for (i = 0; i < 3000; i = i + 1) begin
            @(negedge clk);
            rst = (($random & 63) == 0);
            push = $random;
            pop = $random;
            din = $random;
            #3;
            if ((dout_dut !== dout_ref) || (full_dut !== full_ref) || (empty_dut !== empty_ref) || (count_dut !== count_ref)) begin
                errors = errors + 1;
                if (errors < 6) $display("mismatch at iter %0d: dout=%h/%h full=%h/%h empty=%h/%h count=%h/%h", i, dout_dut, dout_ref, full_dut, full_ref, empty_dut, empty_ref, count_dut, count_ref);
            end
        end
        if (errors == 0) $display("HIDDEN_CHECK_OK");
        else $display("HIDDEN_CHECK_FAIL %0d", errors);
        $finish;
    end
endmodule
