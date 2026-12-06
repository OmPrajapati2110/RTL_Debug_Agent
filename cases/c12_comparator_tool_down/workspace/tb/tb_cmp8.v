`timescale 1ns/1ps
module tb;
    reg [7:0] a, b; wire eq, gt, lt; integer errors = 0, i;
    cmp8 dut (.a(a), .b(b), .eq(eq), .gt(gt), .lt(lt));
    initial begin
        for (i = 0; i < 30; i = i + 1) begin
            a = i * 9; b = 120 - i * 3; #1;
            if (eq !== (a == b) || gt !== (a > b) || lt !== (a < b)) begin errors = errors + 1; $display("a=%0d b=%0d: eq=%b gt=%b lt=%b", a, b, eq, gt, lt); end
        end
    if (errors == 0) $display("TEST PASSED");
    else $display("TEST FAILED: %0d errors", errors);
    $finish;
    end
endmodule
