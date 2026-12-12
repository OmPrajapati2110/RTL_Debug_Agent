module acc_unit (
    input  wire       clk,
    input  wire       rst,
    input  wire       en,
    input  wire       mode,
    input  wire [7:0] din,
    output reg  [7:0] acc
);
    wire [7:0] nxt;
    add_sub u_as (.a(acc), .b(din), .mode(mode), .y(nxt));
    always @(posedge clk) begin
        if (rst)     acc <= 8'd0;
        else if (en) acc <= nxt;
    end
endmodule
