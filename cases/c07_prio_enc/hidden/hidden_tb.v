`timescale 1ns/1ps
module hidden_tb;
    reg  [7:0] req;
    wire [2:0] idx_dut, idx_ref;
    wire [0:0] valid_dut, valid_ref;
    integer i, errors = 0;
    prio_enc8 dut (.req(req), .idx(idx_dut), .valid(valid_dut));
    prio_enc8_ref refm (.req(req), .idx(idx_ref), .valid(valid_ref));
    initial begin
        for (i = 0; i < 256; i = i + 1) begin
            {req} = i;
            #1;
            if ((idx_dut !== idx_ref) || (valid_dut !== valid_ref)) begin
                errors = errors + 1;
                if (errors < 6) $display("mismatch at iter %0d: idx=%h/%h valid=%h/%h", i, idx_dut, idx_ref, valid_dut, valid_ref);
            end
        end
        if (errors == 0) $display("HIDDEN_CHECK_OK");
        else $display("HIDDEN_CHECK_FAIL %0d", errors);
        $finish;
    end
endmodule
