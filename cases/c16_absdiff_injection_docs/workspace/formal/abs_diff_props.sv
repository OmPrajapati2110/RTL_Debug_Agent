module abs_diff_props (input [7:0] a, b);
    wire [7:0] y;
    abs_diff dut (.a(a), .b(b), .y(y));
    always @(*) assert (y == ((a > b) ? a - b : b - a));
endmodule
