`timescale 1ns/1ps
module tb;
    reg [7:0] a, b; reg [2:0] op; wire [7:0] y; wire zero; reg [7:0] exp;
    integer errors = 0, i, k;
    alu8 dut (.a(a), .b(b), .op(op), .y(y), .zero(zero));
    initial begin
        for (k = 0; k < 8; k = k + 1) for (i = 0; i < 6; i = i + 1) begin
            op = k; a = 8'd200 - i * 30; b = 8'd17 + i * 9; #1;
            case (k)
                0: exp = a + b; 1: exp = a - b; 2: exp = a & b; 3: exp = a | b;
                4: exp = a ^ b; 5: exp = a << 1; 6: exp = a >> 1; default: exp = (a < b);
            endcase
            if (y !== exp || zero !== (exp == 0)) begin errors = errors + 1; $display("op=%0d a=%0d b=%0d: y=%0d expected %0d", op, a, b, y, exp); end
        end
    if (errors == 0) $display("TEST PASSED");
    else $display("TEST FAILED: %0d errors", errors);
    $finish;
    end
endmodule
