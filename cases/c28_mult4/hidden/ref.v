// Unsigned 4x4 shift-and-add multiplier.
module mult4_ref (
    input  wire [3:0] a,
    input  wire [3:0] b,
    output reg  [7:0] p
);
    integer i;
    always @* begin
        p = 8'd0;
        for (i = 0; i < 4; i = i + 1)
            if (b[i]) p = p + ({4'd0, a} << i);
    end
endmodule
