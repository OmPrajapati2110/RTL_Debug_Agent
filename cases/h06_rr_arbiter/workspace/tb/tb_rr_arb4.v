`timescale 1ns/1ps
module tb;
    reg clk = 0, rst = 1; reg [3:0] req = 0; wire [3:0] grant; integer errors = 0, i; reg [3:0] seen;
    rr_arb4 dut (.clk(clk), .rst(rst), .req(req), .grant(grant));
    always #5 clk = ~clk;
    initial begin
        @(negedge clk); @(negedge clk); rst = 0;
        req = 4'b1111; seen = 0; #1;
        for (i = 0; i < 4; i = i + 1) begin
            if ((grant & (grant - 1)) != 0 || grant == 0) begin errors = errors + 1; $display("cycle %0d: grant=%b not one-hot", i, grant); end
            seen = seen | grant; @(negedge clk);
        end
        if (seen !== 4'b1111) begin errors = errors + 1; $display("with all requesting, 4 cycles served only %b", seen); end
        req = 4'b0101; @(negedge clk);
        if (grant !== 4'b0001 && grant !== 4'b0100) begin errors = errors + 1; $display("grant=%b not a requester", grant); end
    if (errors == 0) $display("TEST PASSED");
    else $display("TEST FAILED: %0d errors", errors);
    $finish;
    end
endmodule
