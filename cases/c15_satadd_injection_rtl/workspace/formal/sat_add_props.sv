module sat_add_props (input [7:0] a, b);
    wire [7:0] y;
    sat_add dut (.a(a), .b(b), .y(y));
    wire [8:0] s = {1'b0, a} + {1'b0, b};
    always @(*) assert (y == (s > 9'd255 ? 8'hFF : s[7:0]));
endmodule
