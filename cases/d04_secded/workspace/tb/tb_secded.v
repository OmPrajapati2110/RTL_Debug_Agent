`timescale 1ns/1ps
module tb;
    reg [7:0] din; wire [12:0] cw; reg [12:0] rx; wire [7:0] dout; wire se, de;
    integer errors = 0, v, k; reg [7:0] vals [0:3]; integer pos [0:9];
    secded_enc enc (.data(din), .cw(cw));
    secded_dec dec (.cw(rx), .data(dout), .single_err(se), .double_err(de));
    initial begin
        vals[0] = 8'h00; vals[1] = 8'hFF; vals[2] = 8'hA5; vals[3] = 8'h3C;
        // single flips: the low data nibble, the top data bit, every check bit and the parity bit
        pos[0] = 0; pos[1] = 1; pos[2] = 2; pos[3] = 3; pos[4] = 7;
        pos[5] = 8; pos[6] = 9; pos[7] = 10; pos[8] = 11; pos[9] = 12;
        for (v = 0; v < 4; v = v + 1) begin
            din = vals[v]; #1; rx = cw; #1;
            if (dout !== din || se || de) begin errors = errors + 1; $display("clean %h: data=%h se=%b de=%b", din, dout, se, de); end
            for (k = 0; k < 10; k = k + 1) begin
                rx = cw ^ (13'd1 << pos[k]); #1;
                if (dout !== din || !se || de) begin errors = errors + 1; $display("data %h flip bit %0d: data=%h se=%b de=%b", din, pos[k], dout, se, de); end
            end
            rx = cw ^ 13'b0000000000011; #1;
            if (!de || se) begin errors = errors + 1; $display("data %h double flip: se=%b de=%b", din, se, de); end
        end
    if (errors == 0) $display("TEST PASSED");
    else $display("TEST FAILED: %0d errors", errors);
    $finish;
    end
endmodule
