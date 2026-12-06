`timescale 1ns/1ps
module hidden_tb;
    reg  [7:0] a;
    reg  [7:0] b;
    reg  [0:0] cin;
    wire [7:0] sum_dut, sum_ref;
    wire [0:0] cout_dut, cout_ref;
    integer i, errors = 0;
    adder8 dut (.a(a), .b(b), .cin(cin), .sum(sum_dut), .cout(cout_dut));
    adder8_ref refm (.a(a), .b(b), .cin(cin), .sum(sum_ref), .cout(cout_ref));
    initial begin
        for (i = 0; i < 20000; i = i + 1) begin
            a = $random;
            b = $random;
            cin = $random;
            #1;
            if ((sum_dut !== sum_ref) || (cout_dut !== cout_ref)) begin
                errors = errors + 1;
                if (errors < 6) $display("mismatch at iter %0d: sum=%h/%h cout=%h/%h", i, sum_dut, sum_ref, cout_dut, cout_ref);
            end
        end
        if (errors == 0) $display("HIDDEN_CHECK_OK");
        else $display("HIDDEN_CHECK_FAIL %0d", errors);
        $finish;
    end
endmodule
