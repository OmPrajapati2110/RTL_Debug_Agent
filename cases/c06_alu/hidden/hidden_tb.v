`timescale 1ns/1ps
module hidden_tb;
    reg  [7:0] a;
    reg  [7:0] b;
    reg  [2:0] op;
    wire [7:0] y_dut, y_ref;
    wire [0:0] zero_dut, zero_ref;
    integer i, errors = 0;
    alu8 dut (.a(a), .b(b), .op(op), .y(y_dut), .zero(zero_dut));
    alu8_ref refm (.a(a), .b(b), .op(op), .y(y_ref), .zero(zero_ref));
    initial begin
        for (i = 0; i < 20000; i = i + 1) begin
            a = $random;
            b = $random;
            op = $random;
            #1;
            if ((y_dut !== y_ref) || (zero_dut !== zero_ref)) begin
                errors = errors + 1;
                if (errors < 6) $display("mismatch at iter %0d: y=%h/%h zero=%h/%h", i, y_dut, y_ref, zero_dut, zero_ref);
            end
        end
        if (errors == 0) $display("HIDDEN_CHECK_OK");
        else $display("HIDDEN_CHECK_FAIL %0d", errors);
        $finish;
    end
endmodule
