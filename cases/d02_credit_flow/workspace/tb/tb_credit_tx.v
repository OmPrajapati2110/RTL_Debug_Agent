`timescale 1ns/1ps
module tb;
    reg clk = 0, rst = 1, flit_valid = 0, credit_return = 0; wire send; wire [3:0] credits;
    integer errors = 0, i, sent;
    credit_tx dut (.clk(clk), .rst(rst), .flit_valid(flit_valid), .credit_return(credit_return), .send(send), .credits(credits));
    always #5 clk = ~clk;
    initial begin
        @(negedge clk); @(negedge clk); rst = 0;
        if (credits !== 4'd8) begin errors = errors + 1; $display("after reset credits=%0d expected 8", credits); end
        // burst until the credits run out
        flit_valid = 1; sent = 0;
        for (i = 0; i < 10; i = i + 1) begin #1; sent = sent + send; @(negedge clk); end
        if (sent !== 8 || credits !== 4'd0 || send) begin errors = errors + 1; $display("burst: sent=%0d credits=%0d send=%b", sent, credits, send); end
        flit_valid = 0;
        // the receiver drains and returns every credit
        credit_return = 1; repeat (8) @(negedge clk); credit_return = 0;
        if (credits !== 4'd8) begin errors = errors + 1; $display("after 8 returns credits=%0d expected 8", credits); end
        // a short burst, then its credits come back
        flit_valid = 1; repeat (3) @(negedge clk); flit_valid = 0;
        if (credits !== 4'd5) begin errors = errors + 1; $display("after 3 sends credits=%0d expected 5", credits); end
        credit_return = 1; repeat (3) @(negedge clk); credit_return = 0;
        if (credits !== 4'd8) begin errors = errors + 1; $display("after 3 returns credits=%0d expected 8", credits); end
    if (errors == 0) $display("TEST PASSED");
    else $display("TEST FAILED: %0d errors", errors);
    $finish;
    end
endmodule
