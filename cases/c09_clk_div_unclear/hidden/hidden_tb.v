`timescale 1ns/1ps
module hidden_tb;
    wire [0:0] clk_out_dut, clk_out_ref;
    integer i, errors = 0;
    reg clk = 0, rst = 1;
    clk_div dut (.clk(clk), .rst(rst), .clk_out(clk_out_dut));
    clk_div_ref refm (.clk(clk), .rst(rst), .clk_out(clk_out_ref));
    always #5 clk = ~clk;
    initial begin
        repeat (3) @(negedge clk);
        rst = 0;
        for (i = 0; i < 3000; i = i + 1) begin
            @(negedge clk);
            rst = (($random & 63) == 0);
            #3;
            if ((clk_out_dut !== clk_out_ref)) begin
                errors = errors + 1;
                if (errors < 6) $display("mismatch at iter %0d: clk_out=%h/%h", i, clk_out_dut, clk_out_ref);
            end
        end
        if (errors == 0) $display("HIDDEN_CHECK_OK");
        else $display("HIDDEN_CHECK_FAIL %0d", errors);
        $finish;
    end
endmodule
