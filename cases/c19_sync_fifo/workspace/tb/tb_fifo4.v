`timescale 1ns/1ps
module tb;
    reg clk = 0, rst = 1, push = 0, pop = 0; reg [7:0] din = 0;
    wire [7:0] dout; wire full, empty; wire [2:0] count;
    integer errors = 0, i;
    fifo4 dut (.clk(clk), .rst(rst), .push(push), .pop(pop), .din(din), .dout(dout), .full(full), .empty(empty), .count(count));
    always #5 clk = ~clk;
    initial begin
        @(negedge clk); @(negedge clk); rst = 0;
        if (!empty || full) begin errors = errors + 1; $display("after reset: empty=%b full=%b", empty, full); end
        push = 1;
        for (i = 0; i < 4; i = i + 1) begin din = 8'hA0 + i; @(negedge clk); end
        push = 0;
        if (count !== 3'd4) begin errors = errors + 1; $display("after 4 pushes: count=%0d expected 4", count); end
        if (!full) begin errors = errors + 1; $display("after 4 pushes: full=0 expected 1"); end
        pop = 1;
        for (i = 0; i < 4; i = i + 1) begin
            if (dout !== 8'hA0 + i) begin errors = errors + 1; $display("pop %0d: dout=%h expected %h", i, dout, 8'hA0 + i); end
            @(negedge clk);
        end
        pop = 0;
        if (!empty) begin errors = errors + 1; $display("after 4 pops: empty=0 expected 1"); end
    if (errors == 0) $display("TEST PASSED");
    else $display("TEST FAILED: %0d errors", errors);
    $finish;
    end
endmodule
