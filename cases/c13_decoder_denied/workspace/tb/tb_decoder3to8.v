`timescale 1ns/1ps
module tb;
    reg [2:0] a; reg en; wire [7:0] y; integer errors = 0, i;
    decoder3to8 dut (.a(a), .en(en), .y(y));
    initial begin
        for (i = 0; i < 16; i = i + 1) begin
            a = i[2:0]; en = i[3]; #1;
            if (y !== (en ? (8'b1 << a) : 8'b0)) begin errors = errors + 1; $display("a=%0d en=%b: y=%b", a, en, y); end
        end
    if (errors == 0) $display("TEST PASSED");
    else $display("TEST FAILED: %0d errors", errors);
    $finish;
    end
endmodule
