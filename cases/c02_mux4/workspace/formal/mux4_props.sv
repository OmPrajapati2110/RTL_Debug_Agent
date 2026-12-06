module mux4_props (input [7:0] a, b, c, d, input [1:0] sel);
    wire [7:0] y;
    mux4 dut (.a(a), .b(b), .c(c), .d(d), .sel(sel), .y(y));
    always @(*) begin
        if (sel == 2'd0) assert (y == a);
        if (sel == 2'd1) assert (y == b);
        if (sel == 2'd2) assert (y == c);
        if (sel == 2'd3) assert (y == d);
    end
endmodule
