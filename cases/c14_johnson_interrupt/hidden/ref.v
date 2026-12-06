// 4-bit Johnson (twisted ring) counter: 0000,0001,0011,0111,1111,1110,1100,1000,...
module johnson4_ref (
    input  wire       clk,
    input  wire       rst,
    output reg  [3:0] q
);
    always @(posedge clk) begin
        if (rst) q <= 4'b0000;
        else     q <= {q[2:0], ~q[3]};
    end
endmodule
