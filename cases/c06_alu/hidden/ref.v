// op: 0 add, 1 sub (a-b), 2 and, 3 or, 4 xor, 5 shl a, 6 shr a, 7 set-less-than (unsigned)
module alu8_ref (
    input  wire [7:0] a, b,
    input  wire [2:0] op,
    output reg  [7:0] y,
    output wire       zero
);
    always @* begin
        case (op)
            3'd0: y = a + b;
            3'd1: y = a - b;
            3'd2: y = a & b;
            3'd3: y = a | b;
            3'd4: y = a ^ b;
            3'd5: y = a << 1;
            3'd6: y = a >> 1;
            default: y = (a < b) ? 8'd1 : 8'd0;
        endcase
    end
    assign zero = (y == 8'd0);
endmodule
