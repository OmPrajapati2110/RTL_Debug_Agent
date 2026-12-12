`timescale 1ns/1ps
module hidden_tb;
    reg  [11:0] start_addr;
    reg  [1:0] len_sel;
    reg  [3:0] beat;
    wire [11:0] addr_dut, addr_ref;
    integer i, errors = 0;
    axi_wrap_addr dut (.start_addr(start_addr), .len_sel(len_sel), .beat(beat), .addr(addr_dut));
    axi_wrap_addr_ref refm (.start_addr(start_addr), .len_sel(len_sel), .beat(beat), .addr(addr_ref));
    initial begin
        for (i = 0; i < 20000; i = i + 1) begin
            start_addr = $random;
            len_sel = $random;
            beat = $random;
            #1;
            if ((((start_addr[1:0] == 2'b00) && ({1'b0, beat} < (5'd2 << len_sel))) && (addr_dut !== addr_ref))) begin
                errors = errors + 1;
                if (errors < 6) $display("mismatch at iter %0d: addr=%h/%h", i, addr_dut, addr_ref);
            end
        end
        if (errors == 0) $display("HIDDEN_CHECK_OK");
        else $display("HIDDEN_CHECK_FAIL %0d", errors);
        $finish;
    end
endmodule
