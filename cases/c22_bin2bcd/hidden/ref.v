// 7-bit binary to BCD using double dabble: add 3 to any digit >= 5, then shift.
module bin2bcd_ref (
    input  wire [6:0] bin,
    output reg  [3:0] hund,
    output reg  [3:0] tens,
    output reg  [3:0] ones
);
    reg [18:0] sh;
    integer i;
    always @* begin
        sh = {12'd0, bin};
        for (i = 0; i < 7; i = i + 1) begin
            if (sh[10:7]  >= 4'd5) sh[10:7]  = sh[10:7]  + 4'd3;
            if (sh[14:11] >= 4'd5) sh[14:11] = sh[14:11] + 4'd3;
            if (sh[18:15] >= 4'd5) sh[18:15] = sh[18:15] + 4'd3;
            sh = sh << 1;
        end
        ones = sh[10:7]; tens = sh[14:11]; hund = sh[18:15];
    end
endmodule
