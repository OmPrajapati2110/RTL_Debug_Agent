// mode 0: y = a + b, mode 1: y = a - b (two's complement)
module add_sub_ref (
    input  wire [7:0] a, b,
    input  wire       mode,
    output wire [7:0] y
);
    assign y = mode ? (a + ~b + 8'd1) : (a + b);
endmodule

module acc_unit_ref (
    input  wire       clk,
    input  wire       rst,
    input  wire       en,
    input  wire       mode,
    input  wire [7:0] din,
    output reg  [7:0] acc
);
    wire [7:0] nxt;
    add_sub_ref u_as (.a(acc), .b(din), .mode(mode), .y(nxt));
    always @(posedge clk) begin
        if (rst)     acc <= 8'd0;
        else if (en) acc <= nxt;
    end
endmodule
