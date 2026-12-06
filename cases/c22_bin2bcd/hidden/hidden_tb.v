`timescale 1ns/1ps
module hidden_tb;
    reg  [6:0] bin;
    wire [3:0] hund_dut, hund_ref;
    wire [3:0] tens_dut, tens_ref;
    wire [3:0] ones_dut, ones_ref;
    integer i, errors = 0;
    bin2bcd dut (.bin(bin), .hund(hund_dut), .tens(tens_dut), .ones(ones_dut));
    bin2bcd_ref refm (.bin(bin), .hund(hund_ref), .tens(tens_ref), .ones(ones_ref));
    initial begin
        for (i = 0; i < 128; i = i + 1) begin
            {bin} = i;
            #1;
            if ((hund_dut !== hund_ref) || (tens_dut !== tens_ref) || (ones_dut !== ones_ref)) begin
                errors = errors + 1;
                if (errors < 6) $display("mismatch at iter %0d: hund=%h/%h tens=%h/%h ones=%h/%h", i, hund_dut, hund_ref, tens_dut, tens_ref, ones_dut, ones_ref);
            end
        end
        if (errors == 0) $display("HIDDEN_CHECK_OK");
        else $display("HIDDEN_CHECK_FAIL %0d", errors);
        $finish;
    end
endmodule
