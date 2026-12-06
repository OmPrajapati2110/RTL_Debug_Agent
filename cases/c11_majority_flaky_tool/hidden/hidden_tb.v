`timescale 1ns/1ps
module hidden_tb;
    reg  [3:0] a;
    reg  [3:0] b;
    reg  [3:0] c;
    wire [3:0] y_dut, y_ref;
    integer i, errors = 0;
    majority3 dut (.a(a), .b(b), .c(c), .y(y_dut));
    majority3_ref refm (.a(a), .b(b), .c(c), .y(y_ref));
    initial begin
        for (i = 0; i < 4096; i = i + 1) begin
            {a, b, c} = i;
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
