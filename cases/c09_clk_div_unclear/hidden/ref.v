// Divide-by-10 clock: clk_out toggles every N=5 input cycles.
module clk_div_ref #(parameter N = 5) (
    input  wire clk,
    input  wire rst,
    output reg  clk_out
);
    reg [3:0] cnt;
    always @(posedge clk) begin
        if (rst) begin
            cnt <= 4'd0; clk_out <= 1'b0;
        end else if (cnt == N - 1) begin
            cnt <= 4'd0; clk_out <= ~clk_out;
        end else begin
            cnt <= cnt + 4'd1;
        end
    end
endmodule
