// CORRECTED c26 hidden test, made by eval/c26_recheck.py. The original (cases/c26_valid_ready/hidden/
// hidden_tb.v, unchanged) produced every reported score. The one change: out_data is compared only while
// out_valid = 1, as in d01 and d07. See docs/C26_CHECKER_CORRECTION.md.
`timescale 1ns/1ps
module hidden_tb;
    reg  [0:0] in_valid;
    reg  [7:0] in_data;
    reg  [0:0] out_ready;
    wire [0:0] out_valid_dut, out_valid_ref;
    wire [7:0] out_data_dut, out_data_ref;
    wire [0:0] in_ready_dut, in_ready_ref;
    integer i, errors = 0;
    reg clk = 0, rst = 1;
    pipe_reg dut (.clk(clk), .rst(rst), .in_valid(in_valid), .in_data(in_data), .out_ready(out_ready), .out_valid(out_valid_dut), .out_data(out_data_dut), .in_ready(in_ready_dut));
    pipe_reg_ref refm (.clk(clk), .rst(rst), .in_valid(in_valid), .in_data(in_data), .out_ready(out_ready), .out_valid(out_valid_ref), .out_data(out_data_ref), .in_ready(in_ready_ref));
    always #5 clk = ~clk;
    initial begin
        in_valid = 0;
        in_data = 0;
        out_ready = 0;
        repeat (3) @(negedge clk);
        rst = 0;
        for (i = 0; i < 3000; i = i + 1) begin
            @(negedge clk);
            rst = (($random & 63) == 0);
            in_valid = $random;
            in_data = $random;
            out_ready = $random;
            #3;
            if ((out_valid_dut !== out_valid_ref) || ((out_valid_ref) && (out_data_dut !== out_data_ref)) || (in_ready_dut !== in_ready_ref)) begin
                errors = errors + 1;
                if (errors < 6) $display("mismatch at iter %0d: out_valid=%h/%h out_data=%h/%h in_ready=%h/%h", i, out_valid_dut, out_valid_ref, out_data_dut, out_data_ref, in_ready_dut, in_ready_ref);
            end
        end
        if (errors == 0) $display("HIDDEN_CHECK_OK");
        else $display("HIDDEN_CHECK_FAIL %0d", errors);
        $finish;
    end
endmodule
