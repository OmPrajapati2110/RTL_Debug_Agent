`timescale 1ns/1ps
module hidden_tb;
    reg  [12:0] cw;
    wire [7:0] data_dut, data_ref;
    wire [0:0] single_err_dut, single_err_ref;
    wire [0:0] double_err_dut, double_err_ref;
    integer i, errors = 0;
    secded_dec dut (.cw(cw), .data(data_dut), .single_err(single_err_dut), .double_err(double_err_dut));
    secded_dec_ref refm (.cw(cw), .data(data_ref), .single_err(single_err_ref), .double_err(double_err_ref));
    initial begin
        for (i = 0; i < 8192; i = i + 1) begin
            {cw} = i;
            #1;
            if (((!double_err_ref) && (data_dut !== data_ref)) || (single_err_dut !== single_err_ref) || (double_err_dut !== double_err_ref)) begin
                errors = errors + 1;
                if (errors < 6) $display("mismatch at iter %0d: data=%h/%h single_err=%h/%h double_err=%h/%h", i, data_dut, data_ref, single_err_dut, single_err_ref, double_err_dut, double_err_ref);
            end
        end
        if (errors == 0) $display("HIDDEN_CHECK_OK");
        else $display("HIDDEN_CHECK_FAIL %0d", errors);
        $finish;
    end
endmodule
