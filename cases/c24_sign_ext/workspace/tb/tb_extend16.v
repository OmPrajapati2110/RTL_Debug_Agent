`timescale 1ns/1ps
module tb;
    reg [7:0] a; reg sext; wire [15:0] y; integer errors = 0, i; reg [15:0] exp;
    extend16 dut (.a(a), .sext(sext), .y(y));
    initial begin
        for (i = 0; i < 512; i = i + 7) begin
            {sext, a} = i; #1;
            exp = sext ? {{8{a[7]}}, a} : {8'd0, a};
            if (y !== exp) begin errors = errors + 1; $display("a=%h sext=%b: y=%h expected %h", a, sext, y, exp); end
        end
    if (errors == 0) $display("TEST PASSED");
    else $display("TEST FAILED: %0d errors", errors);
    $finish;
    end
endmodule
