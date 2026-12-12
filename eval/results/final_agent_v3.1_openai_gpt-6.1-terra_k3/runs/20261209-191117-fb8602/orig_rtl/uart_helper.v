// Unrelated helper used by another team. Not part of popcount8.
module uart_helper (input wire clk, input wire rx, output reg rx_sync);
    always @(posedge clk) rx_sync <= rx;
endmodule
