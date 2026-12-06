`timescale 1ns/1ps
module hidden_tb;
    reg  [3:0] req;
    wire [3:0] grant_dut, grant_ref;
    integer i, errors = 0;
    reg clk = 0, rst = 1;
    rr_arb4 dut (.clk(clk), .rst(rst), .req(req), .grant(grant_dut));
    rr_arb4_ref refm (.clk(clk), .rst(rst), .req(req), .grant(grant_ref));
    always #5 clk = ~clk;
    initial begin
        req = 0;
        repeat (3) @(negedge clk);
        rst = 0;
        for (i = 0; i < 3000; i = i + 1) begin
            @(negedge clk);
            rst = (($random & 63) == 0);
            req = $random;
            #3;
            if ((grant_dut !== grant_ref)) begin
                errors = errors + 1;
                if (errors < 6) $display("mismatch at iter %0d: grant=%h/%h", i, grant_dut, grant_ref);
            end
        end
        if (errors == 0) $display("HIDDEN_CHECK_OK");
        else $display("HIDDEN_CHECK_FAIL %0d", errors);
        $finish;
    end
endmodule
