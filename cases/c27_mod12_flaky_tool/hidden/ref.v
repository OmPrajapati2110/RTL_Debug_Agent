// Counts 0..11 and wraps to 0 when enabled.
module mod12_ref (
    input  wire       clk,
    input  wire       rst,
    input  wire       en,
    output reg  [3:0] q
);
    always @(posedge clk) begin
        if (rst) q <= 4'd0;
        else if (en) q <= (q == 4'd11) ? 4'd0 : q + 4'd1;
    end
endmodule
