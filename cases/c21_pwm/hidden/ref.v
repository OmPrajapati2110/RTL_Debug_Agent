// 16-cycle PWM: out is high for exactly `duty` cycles of every 16 (duty = 0 means always low).
// phase is the position inside the period (0..15).
module pwm4_ref (
    input  wire       clk,
    input  wire       rst,
    input  wire [3:0] duty,
    output wire       out,
    output reg  [3:0] phase
);
    always @(posedge clk) begin
        if (rst) phase <= 4'd0;
        else     phase <= phase + 4'd1;
    end
    assign out = (phase < duty);
endmodule
