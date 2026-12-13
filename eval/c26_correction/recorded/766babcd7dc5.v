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
    assign in_ready = !out_valid || out_ready; // Register is ready if out_valid is low or out_ready is high

    always @(posedge clk) begin
        if (rst) begin
            out_valid <= 1'b0; out_data <= 8'd0;
        end else if (in_ready && in_valid) begin
            out_valid <= 1'b1; // Set valid only if in_ready and in_valid are true
            out_data  <= in_data;
        end else if (out_ready) begin
            out_valid <= 1'b0; // Clear valid when out is ready
        end
    end
endmodule