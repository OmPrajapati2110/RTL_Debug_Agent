`timescale 1ns/1ps
module hidden_tb;
    reg  [0:0] x;
    wire [0:0] detect_dut, detect_ref;
    integer i, errors = 0;
    reg clk = 0, rst = 1;
    seq1011 dut (.clk(clk), .rst(rst), .x(x), .detect(detect_dut));
    seq1011_ref refm (.clk(clk), .rst(rst), .x(x), .detect(detect_ref));
    always #5 clk = ~clk;
    initial begin
        x = 0;
        repeat (3) @(negedge clk);
        rst = 0;
        for (i = 0; i < 3000; i = i + 1) begin
            @(negedge clk);
            rst = (($random & 63) == 0);
            x = $random;
            #3;
            if ((detect_dut !== detect_ref)) begin
                errors = errors + 1;
                if (errors < 6) $display("mismatch at iter %0d: detect=%h/%h", i, detect_dut, detect_ref);
            end
        end
        if (errors == 0) $display("HIDDEN_CHECK_OK");
        else $display("HIDDEN_CHECK_FAIL %0d", errors);
        $finish;
    end
endmodule
