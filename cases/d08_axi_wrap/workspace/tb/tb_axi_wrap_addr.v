`timescale 1ns/1ps
module tb;
    reg [11:0] start_addr; reg [1:0] len_sel; reg [3:0] beat; wire [11:0] addr;
    integer errors = 0, s, l, b, beats, base, exp; integer starts [0:3];
    axi_wrap_addr dut (.start_addr(start_addr), .len_sel(len_sel), .beat(beat), .addr(addr));
    initial begin
        starts[0] = 12'h000; starts[1] = 12'h104; starts[2] = 12'h23C; starts[3] = 12'hFF8;
        for (l = 0; l < 3; l = l + 1) begin            // WRAP2, WRAP4, WRAP8
            beats = 2 << l;
            for (s = 0; s < 4; s = s + 1) begin
                start_addr = starts[s]; len_sel = l;
                base = start_addr - (start_addr % (beats * 4));
                for (b = 0; b < beats; b = b + 1) begin
                    beat = b; #1;
                    exp = base + ((start_addr - base + 4 * b) % (beats * 4));
                    if (addr !== exp[11:0]) begin errors = errors + 1; $display("WRAP%0d start %h beat %0d: addr=%h expected %h", beats, start_addr, b, addr, exp[11:0]); end
                end
            end
        end
    if (errors == 0) $display("TEST PASSED");
    else $display("TEST FAILED: %0d errors", errors);
    $finish;
    end
endmodule
