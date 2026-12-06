`timescale 1ns/1ps
module tb;
    reg [7:0] a; wire [7:0] y; integer errors = 0, i, v, e;
    clamp50 dut (.a(a), .y(y));
    initial begin
        for (i = 0; i < 256; i = i + 1) begin
            a = i; #1; v = (i > 127) ? i - 256 : i;
            e = (v > 50) ? 50 : (v < -50) ? -50 : v;
            if ($signed(y) !== e) begin errors = errors + 1; if (errors < 6) $display("a=%0d: y=%0d expected %0d", v, $signed(y), e); end
        end
    if (errors == 0) $display("TEST PASSED");
    else $display("TEST FAILED: %0d errors", errors);
    $finish;
    end
endmodule
