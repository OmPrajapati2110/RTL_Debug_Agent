module mult4_props (input [3:0] a, input [3:0] b);
    wire [7:0] p;
    mult4 dut (.a(a), .b(b), .p(p));
    always @(*) assert (p == {4'd0, a} * {4'd0, b});
endmodule
