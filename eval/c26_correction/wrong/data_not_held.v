// WRONG on purpose: valid and ready are right, but out_data takes in_data whenever in_valid is high, so a stalled beat changes while out_valid = 1
// One-stage valid/ready pipeline register. It can accept new data whenever it is empty
// or its current data is being taken this cycle. Data is held stable while stalled.
module pipe_reg (
    input  wire       clk,
    input  wire       rst,
    input  wire       in_valid,
    input  wire [7:0] in_data,
    input  wire       out_ready,
    output reg        out_valid,
    output reg  [7:0] out_data,
    output wire       in_ready
);
    assign in_ready = !out_valid || out_ready;
    always @(posedge clk) begin
        if (rst) begin
            out_valid <= 1'b0; out_data <= 8'd0;
        end else begin
            if (in_ready) out_valid <= in_valid;
            if (in_valid) out_data  <= in_data;
        end
    end
endmodule
