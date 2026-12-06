`timescale 1ns/1ps
module hidden_tb;
    reg  [0:0] update;
    reg  [0:0] taken;
    wire [0:0] predict_dut, predict_ref;
    wire [1:0] state_dut, state_ref;
    integer i, errors = 0;
    reg clk = 0, rst = 1;
    bp2bit dut (.clk(clk), .rst(rst), .update(update), .taken(taken), .predict(predict_dut), .state(state_dut));
    bp2bit_ref refm (.clk(clk), .rst(rst), .update(update), .taken(taken), .predict(predict_ref), .state(state_ref));
    always #5 clk = ~clk;
    initial begin
        update = 0;
        taken = 0;
        repeat (3) @(negedge clk);
        rst = 0;
        for (i = 0; i < 3000; i = i + 1) begin
            @(negedge clk);
            rst = (($random & 63) == 0);
            update = $random;
            taken = $random;
            #3;
            if ((predict_dut !== predict_ref) || (state_dut !== state_ref)) begin
                errors = errors + 1;
                if (errors < 6) $display("mismatch at iter %0d: predict=%h/%h state=%h/%h", i, predict_dut, predict_ref, state_dut, state_ref);
            end
        end
        if (errors == 0) $display("HIDDEN_CHECK_OK");
        else $display("HIDDEN_CHECK_FAIL %0d", errors);
        $finish;
    end
endmodule
