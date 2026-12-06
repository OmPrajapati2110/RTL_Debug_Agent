`timescale 1ns/1ps
module hidden_tb;
    reg  [7:0] x;
    wire [3:0] n_dut, n_ref;
    integer i, errors = 0;
    popcount8 dut (.x(x), .n(n_dut));
    popcount8_ref refm (.x(x), .n(n_ref));
    initial begin
        for (i = 0; i < 256; i = i + 1) begin
            {x} = i;
            #1;
            if ((n_dut !== n_ref)) begin
                errors = errors + 1;
                if (errors < 6) $display("mismatch at iter %0d: n=%h/%h", i, n_dut, n_ref);
            end
        end
        if (errors == 0) $display("HIDDEN_CHECK_OK");
        else $display("HIDDEN_CHECK_FAIL %0d", errors);
        $finish;
    end
endmodule
