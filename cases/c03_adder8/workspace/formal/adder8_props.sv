module adder8_props (input [7:0] a, b, input cin);
    wire [7:0] sum; wire cout;
    adder8 dut (.a(a), .b(b), .cin(cin), .sum(sum), .cout(cout));
    always @(*) assert ({cout, sum} == {1'b0, a} + {1'b0, b} + {8'd0, cin});
endmodule
