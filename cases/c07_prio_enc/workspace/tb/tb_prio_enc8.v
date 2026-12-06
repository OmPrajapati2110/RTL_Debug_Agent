`timescale 1ns/1ps
module tb;
    reg [7:0] req; wire [2:0] idx; wire valid; integer errors = 0, i, j; reg [2:0] exp;
    prio_enc8 dut (.req(req), .idx(idx), .valid(valid));
    initial begin
        for (i = 0; i < 256; i = i + 17) begin
            req = i; #1; exp = 0;
            for (j = 0; j < 8; j = j + 1) if (req[j]) exp = j;
            if (valid !== (req != 0) || (req != 0 && idx !== exp)) begin errors = errors + 1; $display("req=%b: idx=%0d valid=%b expected idx=%0d", req, idx, valid, exp); end
        end
    if (errors == 0) $display("TEST PASSED");
    else $display("TEST FAILED: %0d errors", errors);
    $finish;
    end
endmodule
