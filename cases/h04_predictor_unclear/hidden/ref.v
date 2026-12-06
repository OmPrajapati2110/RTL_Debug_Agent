// 2-bit saturating counter branch predictor. 0,1 predict not-taken; 2,3 predict taken.
// Resets to 1 (weakly not-taken). Saturates at 0 and 3.
module bp2bit_ref (
    input  wire       clk,
    input  wire       rst,
    input  wire       update,
    input  wire       taken,
    output reg  [1:0] state,
    output wire       predict
);
    always @(posedge clk) begin
        if (rst) state <= 2'd1;
        else if (update) begin
            if (taken  && state != 2'd3) state <= state + 2'd1;
            else if (!taken && state != 2'd0) state <= state - 2'd1;
        end
    end
    assign predict = state[1];
endmodule
