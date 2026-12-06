`timescale 1ns/1ps
module tb;
    reg [7:0] a = 8'h11, b = 8'h22, c = 8'h33, d = 8'h44; reg [1:0] sel; wire [7:0] y;
    integer errors = 0, i; reg [7:0] exp;
    mux4 dut (.a(a), .b(b), .c(c), .d(d), .sel(sel), .y(y));
    initial begin
        for (i = 0; i < 4; i = i + 1) begin
            sel = i; #1;
            exp = (i == 0) ? a : (i == 1) ? b : (i == 2) ? c : d;
            if (y !== exp) begin errors = errors + 1; $display("sel=%0d: y=%h expected %h", sel, y, exp); end
        end
    if (errors == 0) $display("TEST PASSED");
    else $display("TEST FAILED: %0d errors", errors);
    $finish;
    end
endmodule
