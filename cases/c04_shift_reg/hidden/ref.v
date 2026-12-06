// 8-bit serial-in, parallel-out shift register. New bits enter at the LSB and move toward the MSB.
module shift_reg_ref (
    input  wire       clk,
    input  wire       rst,
    input  wire       en,
    input  wire       din,
    output reg  [7:0] q
);
    always @(posedge clk) begin
        if (rst)     q <= 8'h00;
        else if (en) q <= {q[6:0], din};
    end
endmodule
