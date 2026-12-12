// 8-entry FIFO with valid/ready on both sides (show-ahead: out_data is the oldest word).
// in_ready = !full || out_ready: when full, a word is still accepted in a cycle where one is taken.
// A word is accepted exactly when in_valid && in_ready, and delivered when out_valid && out_ready.
module fifo8_ref (
    input  wire       clk,
    input  wire       rst,
    input  wire       in_valid,
    input  wire [7:0] in_data,
    output wire       in_ready,
    output wire       out_valid,
    output wire [7:0] out_data,
    input  wire       out_ready,
    output reg  [3:0] count
);
    reg [7:0] mem [0:7];
    reg [2:0] wp, rp;
    wire full = (count == 4'd8);
    assign out_valid = (count != 4'd0);
    assign in_ready  = !full || out_ready;
    wire push = in_valid && in_ready;
    wire pop  = out_valid && out_ready;
    always @(posedge clk) begin
        if (rst) begin
            wp <= 3'd0; rp <= 3'd0; count <= 4'd0;
        end else begin
            if (push) begin mem[wp] <= in_data; wp <= wp + 3'd1; end
            if (pop) rp <= rp + 3'd1;
            count <= count + {3'd0, push} - {3'd0, pop};
        end
    end
    assign out_data = mem[rp];
endmodule
