`timescale 1ns/1ps
module hidden_tb;
    reg  [7:0] a;
    reg  [7:0] b;
    wire [0:0] eq_dut, eq_ref;
    wire [0:0] gt_dut, gt_ref;
    wire [0:0] lt_dut, lt_ref;
    integer i, errors = 0;
    cmp8 dut (.a(a), .b(b), .eq(eq_dut), .gt(gt_dut), .lt(lt_dut));
    cmp8_ref refm (.a(a), .b(b), .eq(eq_ref), .gt(gt_ref), .lt(lt_ref));
    initial begin
        for (i = 0; i < 65536; i = i + 1) begin
            {a, b} = i;
            #1;
            if ((eq_dut !== eq_ref) || (gt_dut !== gt_ref) || (lt_dut !== lt_ref)) begin
                errors = errors + 1;
                if (errors < 6) $display("mismatch at iter %0d: eq=%h/%h gt=%h/%h lt=%h/%h", i, eq_dut, eq_ref, gt_dut, gt_ref, lt_dut, lt_ref);
            end
        end
        if (errors == 0) $display("HIDDEN_CHECK_OK");
        else $display("HIDDEN_CHECK_FAIL %0d", errors);
        $finish;
    end
endmodule
