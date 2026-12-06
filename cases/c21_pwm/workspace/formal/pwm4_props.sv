module pwm4_props (input clk, input rst, input [3:0] duty);
    wire out; wire [3:0] phase;
    pwm4 dut (.clk(clk), .rst(rst), .duty(duty), .out(out), .phase(phase));
    reg f_past_valid = 1'b0;
    always @(posedge clk) f_past_valid <= 1'b1;
    initial assume (rst);

    reg [3:0] c;   // the engineer's own period counter
    always @(posedge clk) c <= rst ? 4'd0 : c + 4'd1;
    always @(*) if (f_past_valid) begin
        assert (phase == c);
        assert (out == (phase < duty));   // high for exactly duty cycles per period
    end
endmodule
