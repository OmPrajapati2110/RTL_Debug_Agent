// AXI-stream register slice with a skid register (holds up to 2 beats).
// - in_ready is registered: in_ready == !skid_valid, so there is no combinational path from out_ready to in_ready.
// - out_valid/out_data are registered. While out_valid && !out_ready they hold their values (AXI rule).
// - A beat accepted while the output is stalled is parked in the skid register and is sent next, in order.
module skid_buffer_ref (
    input  wire       clk,
    input  wire       rst,
    input  wire       in_valid,
    input  wire [7:0] in_data,
    output wire       in_ready,
    output reg        out_valid,
    output reg  [7:0] out_data,
    input  wire       out_ready
);
    reg       skid_valid;
    reg [7:0] skid_data;
    wire in_fire   = in_valid && in_ready;
    wire out_moves = !out_valid || out_ready;   // the output register can take a new beat this cycle
    assign in_ready = !skid_valid;
    always @(posedge clk) begin
        if (rst) begin
            out_valid  <= 1'b0;
            out_data   <= 8'd0;
            skid_valid <= 1'b0;
            skid_data  <= 8'd0;
        end else if (out_moves) begin
            if (skid_valid) begin               // send the parked beat first
                out_valid  <= 1'b1;
                out_data   <= skid_data;
                skid_valid <= 1'b0;
            end else begin                      // pass the new beat straight through
                out_valid <= in_fire;
                if (in_fire) out_data <= in_data;
            end
        end else if (in_fire) begin             // output stalled: park the new beat
            skid_valid <= 1'b1;
            skid_data  <= in_data;
        end
    end
endmodule
