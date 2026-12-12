`timescale 1ns/1ps
module hidden_tb;
    reg  [2:0] bits;
    reg  [0:0] access;
    reg  [1:0] way;
    wire [1:0] victim_dut, victim_ref;
    wire [2:0] next_bits_dut, next_bits_ref;
    integer i, errors = 0;
    plru4 dut (.bits(bits), .access(access), .way(way), .victim(victim_dut), .next_bits(next_bits_dut));
    plru4_ref refm (.bits(bits), .access(access), .way(way), .victim(victim_ref), .next_bits(next_bits_ref));
    initial begin
        for (i = 0; i < 64; i = i + 1) begin
            {bits, access, way} = i;
            #1;
            if ((victim_dut !== victim_ref) || (next_bits_dut !== next_bits_ref)) begin
                errors = errors + 1;
                if (errors < 6) $display("mismatch at iter %0d: victim=%h/%h next_bits=%h/%h", i, victim_dut, victim_ref, next_bits_dut, next_bits_ref);
            end
        end
        if (errors == 0) $display("HIDDEN_CHECK_OK");
        else $display("HIDDEN_CHECK_FAIL %0d", errors);
        $finish;
    end
endmodule
