// Priority: rst > load > en. When en: count up if up else down.
module updown8_ref (
    input  wire       clk,
    input  wire       rst,
    input  wire       load,
    input  wire       en,
    input  wire       up,
    input  wire [7:0] din,
    output reg  [7:0] q
);
    always @(posedge clk) begin
        if (rst)       q <= 8'd0;
        else if (load) q <= din;
        else if (en)   q <= up ? q + 8'd1 : q - 8'd1;
    end
endmodule
