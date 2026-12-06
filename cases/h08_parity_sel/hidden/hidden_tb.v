`timescale 1ns/1ps
module hidden_tb;
    reg  [7:0] data;
    reg  [0:0] odd;
    wire [0:0] p_dut, p_ref;
    integer i, errors = 0;
    parity_sel dut (.data(data), .odd(odd), .p(p_dut));
    parity_sel_ref refm (.data(data), .odd(odd), .p(p_ref));
    initial begin
        for (i = 0; i < 512; i = i + 1) begin
            {data, odd} = i;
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
