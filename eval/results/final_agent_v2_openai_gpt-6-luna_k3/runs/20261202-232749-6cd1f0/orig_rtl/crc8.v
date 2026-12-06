module crc8 (
    input  wire       clk,
    input  wire       rst,
    input  wire       en,
    input  wire [7:0] din,
    output reg  [7:0] crc
);
    integer i;
    reg [7:0] c;
    always @(posedge clk) begin
        if (rst) crc <= 8'h00;
        else if (en) begin
            c = crc ^ din;
            for (i = 0; i < 8; i = i + 1)
                c = c[7] ? (c << 1) ^ 8'h07 : (c << 1);
            crc <= c;
        end
    end
endmodule
