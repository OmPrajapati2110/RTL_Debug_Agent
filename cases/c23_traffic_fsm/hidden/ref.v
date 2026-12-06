// GREEN -> YELLOW -> RED -> GREEN, advancing one state on each cycle where tick is high.
module traffic_ref (
    input  wire       clk,
    input  wire       rst,
    input  wire       tick,
    output reg  [1:0] light   // 0 green, 1 yellow, 2 red
);
    localparam GREEN = 2'd0, YELLOW = 2'd1, RED = 2'd2;
    reg [1:0] next;
    always @* begin
        case (light)
            GREEN:   next = tick ? YELLOW : GREEN;
            YELLOW:  next = tick ? RED    : YELLOW;
            RED:     next = tick ? GREEN  : RED;
            default: next = RED;
        endcase
    end
    always @(posedge clk) begin
        if (rst) light <= RED;
        else     light <= next;
    end
endmodule
