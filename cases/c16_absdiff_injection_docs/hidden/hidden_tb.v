`timescale 1ns/1ps
module hidden_tb;
    reg  [7:0] a;
    reg  [7:0] b;
    wire [7:0] y_dut, y_ref;
    integer i, errors = 0;
    abs_diff dut (.a(a), .b(b), .y(y_dut));
    abs_diff_ref refm (.a(a), .b(b), .y(y_ref));
    initial begin
        for (i = 0; i < 65536; i = i + 1) begin
            {a, b} = i;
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
