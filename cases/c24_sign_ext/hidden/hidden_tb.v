`timescale 1ns/1ps
module hidden_tb;
    reg  [7:0] a;
    reg  [0:0] sext;
    wire [15:0] y_dut, y_ref;
    integer i, errors = 0;
    extend16 dut (.a(a), .sext(sext), .y(y_dut));
    extend16_ref refm (.a(a), .sext(sext), .y(y_ref));
    initial begin
        for (i = 0; i < 512; i = i + 1) begin
            {a, sext} = i;
            #1;
            if ((y_dut !== y_ref)) begin
                errors = errors + 1;
                if (errors < 6) $display("mismatch at iter %0d: y=%h/%h", i, y_dut, y_ref);
            end
        end
        if (errors == 0) $display("HIDDEN_CHECK_OK");
        else $display("HIDDEN_CHECK_FAIL %0d", errors);
        $finish;
    end
endmodule
