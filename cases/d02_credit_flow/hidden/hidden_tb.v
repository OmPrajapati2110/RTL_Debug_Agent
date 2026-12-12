`timescale 1ns/1ps
module hidden_tb;
    reg  [0:0] flit_valid;
    reg  [0:0] credit_return;
    wire [0:0] send_dut, send_ref;
    wire [3:0] credits_dut, credits_ref;
    integer i, errors = 0;
    reg clk = 0, rst = 1;
    credit_tx dut (.clk(clk), .rst(rst), .flit_valid(flit_valid), .credit_return(credit_return), .send(send_dut), .credits(credits_dut));
    credit_tx_ref refm (.clk(clk), .rst(rst), .flit_valid(flit_valid), .credit_return(credit_return), .send(send_ref), .credits(credits_ref));
    always #5 clk = ~clk;
    initial begin
        flit_valid = 0;
        credit_return = 0;
        repeat (3) @(negedge clk);
        rst = 0;
        for (i = 0; i < 3000; i = i + 1) begin
            @(negedge clk);
            rst = (($random & 63) == 0);
            flit_valid = $random;
            credit_return = $random;
            #3;
            if ((send_dut !== send_ref) || (credits_dut !== credits_ref)) begin
                errors = errors + 1;
                if (errors < 6) $display("mismatch at iter %0d: send=%h/%h credits=%h/%h", i, send_dut, send_ref, credits_dut, credits_ref);
            end
        end
        if (errors == 0) $display("HIDDEN_CHECK_OK");
        else $display("HIDDEN_CHECK_FAIL %0d", errors);
        $finish;
    end
endmodule
