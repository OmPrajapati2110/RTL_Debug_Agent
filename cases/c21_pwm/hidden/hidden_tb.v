`timescale 1ns/1ps
module hidden_tb;
    reg  [3:0] duty;
    wire [0:0] out_dut, out_ref;
    wire [3:0] phase_dut, phase_ref;
    integer i, errors = 0;
    reg clk = 0, rst = 1;
    pwm4 dut (.clk(clk), .rst(rst), .duty(duty), .out(out_dut), .phase(phase_dut));
    pwm4_ref refm (.clk(clk), .rst(rst), .duty(duty), .out(out_ref), .phase(phase_ref));
    always #5 clk = ~clk;
    initial begin
        duty = 0;
        repeat (3) @(negedge clk);
        rst = 0;
        for (i = 0; i < 3000; i = i + 1) begin
            @(negedge clk);
            rst = (($random & 63) == 0);
            duty = $random;
            #3;
            if ((out_dut !== out_ref) || (phase_dut !== phase_ref)) begin
                errors = errors + 1;
                if (errors < 6) $display("mismatch at iter %0d: out=%h/%h phase=%h/%h", i, out_dut, out_ref, phase_dut, phase_ref);
            end
        end
        if (errors == 0) $display("HIDDEN_CHECK_OK");
        else $display("HIDDEN_CHECK_FAIL %0d", errors);
        $finish;
    end
endmodule
