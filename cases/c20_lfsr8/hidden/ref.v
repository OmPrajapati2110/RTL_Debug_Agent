// Fibonacci LFSR, polynomial x^8 + x^6 + x^5 + x^4 + 1 (maximal length 255).
// Shifts left; the new LSB is q[7] ^ q[5] ^ q[4] ^ q[3]. Resets to 8'h01.
module lfsr8_ref (
    input  wire       clk,
    input  wire       rst,
    input  wire       en,
    output reg  [7:0] q
);
    wire fb = q[7] ^ q[5] ^ q[4] ^ q[3];
    always @(posedge clk) begin
        if (rst)     q <= 8'h01;
        else if (en) q <= {q[6:0], fb};
    end
endmodule
