`timescale 1ns/1ps
module tb;
    reg [7:0] data; reg odd; wire p; integer errors = 0, i;
    parity_sel dut (.data(data), .odd(odd), .p(p));
    initial begin
        for (i = 0; i < 512; i = i + 11) begin
            {odd, data} = i; #1;
            if ((^{data, p}) !== odd) begin errors = errors + 1; $display("data=%b odd=%b: p=%b gives wrong total parity", data, odd, p); end
        end
    if (errors == 0) $display("TEST PASSED");
    else $display("TEST FAILED: %0d errors", errors);
    $finish;
    end
endmodule
