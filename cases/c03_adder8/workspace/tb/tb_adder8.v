`timescale 1ns/1ps
module tb;
    reg [7:0] a, b; reg cin; wire [7:0] sum; wire cout;
    integer errors = 0, i; reg [8:0] exp;
    adder8 dut (.a(a), .b(b), .cin(cin), .sum(sum), .cout(cout));
    initial begin
        for (i = 0; i < 40; i = i + 1) begin
            a = i * 37; b = 255 - i * 11; cin = i[0]; #1;
            exp = a + b + cin;
            if ({cout, sum} !== exp) begin errors = errors + 1; $display("%0d+%0d+%0d = %0d expected %0d", a, b, cin, {cout, sum}, exp); end
        end
    if (errors == 0) $display("TEST PASSED");
    else $display("TEST FAILED: %0d errors", errors);
    $finish;
    end
endmodule
