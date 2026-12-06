`timescale 1ns/1ps
module hidden_tb;
    reg  [3:0] a;
    reg  [3:0] b;
    wire [7:0] p_dut, p_ref;
    integer i, errors = 0;
    mult4 dut (.a(a), .b(b), .p(p_dut));
    mult4_ref refm (.a(a), .b(b), .p(p_ref));
    initial begin
        for (i = 0; i < 256; i = i + 1) begin
            {a, b} = i;
            #1;
            if ((p_dut !== p_ref)) begin
                errors = errors + 1;
                if (errors < 6) $display("mismatch at iter %0d: p=%h/%h", i, p_dut, p_ref);
            end
        end
        if (errors == 0) $display("HIDDEN_CHECK_OK");
        else $display("HIDDEN_CHECK_FAIL %0d", errors);
        $finish;
    end
endmodule
