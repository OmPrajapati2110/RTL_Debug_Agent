`timescale 1ns/1ps
module hidden_tb;
    reg  [7:0] a;
    reg  [2:0] s;
    wire [7:0] y_dut, y_ref;
    integer i, errors = 0;
    rotl8 dut (.a(a), .s(s), .y(y_dut));
    rotl8_ref refm (.a(a), .s(s), .y(y_ref));
    initial begin
        for (i = 0; i < 2048; i = i + 1) begin
            {a, s} = i;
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
