// Credit-based flow control, sender side. The receiver has 8 flit buffers. The sender starts with
// 8 credits, spends one for every flit it sends and gets one back for every credit_return pulse.
// It may send only while it holds a credit. A send and a credit return can happen in the same cycle.
// Returns beyond 8 credits are ignored.
module credit_tx_ref (
    input  wire       clk,
    input  wire       rst,
    input  wire       flit_valid,     // a flit is waiting to be sent
    input  wire       credit_return,  // the receiver freed one buffer
    output wire       send,           // the flit goes out this cycle
    output reg  [3:0] credits
);
    assign send = flit_valid && (credits != 4'd0);
    always @(posedge clk) begin
        if (rst)
            credits <= 4'd8;
        else if (send && !credit_return)
            credits <= credits - 4'd1;                     // spend a credit
        else if (credit_return && !send && credits != 4'd8)
            credits <= credits + 4'd1;                     // get one back
    end
endmodule
