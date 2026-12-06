`timescale 1ns/1ps
module tb;
    reg clk = 0, rst = 1, update = 0, taken = 0; wire [1:0] state; wire predict; reg [1:0] exp;
    reg [19:0] outcomes = 20'b1111_1100_0000_1011_0111; integer errors = 0, i;
    bp2bit dut (.clk(clk), .rst(rst), .update(update), .taken(taken), .state(state), .predict(predict));
    always #5 clk = ~clk;
    initial begin
        @(negedge clk); @(negedge clk); rst = 0; exp = 1;
        if (state !== 2'd1) begin errors = errors + 1; $display("after reset: state=%0d expected 1", state); end
        update = 1;
        for (i = 19; i >= 0; i = i - 1) begin
            taken = outcomes[i]; @(negedge clk);
            if (taken && exp != 3) exp = exp + 1; else if (!taken && exp != 0) exp = exp - 1;
            if (state !== exp || predict !== exp[1]) begin errors = errors + 1; $display("step %0d taken=%b: state=%0d expected %0d", 19 - i, taken, state, exp); end
        end
    if (errors == 0) $display("TEST PASSED");
    else $display("TEST FAILED: %0d errors", errors);
    $finish;
    end
endmodule
