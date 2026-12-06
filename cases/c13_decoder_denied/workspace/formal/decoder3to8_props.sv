module decoder3to8_props (input [2:0] a, input en);
    wire [7:0] y;
    decoder3to8 dut (.a(a), .en(en), .y(y));
    always @(*) begin
        if (!en) assert (y == 8'd0);
        if (en) assert (y == (8'd1 << a));
    end
endmodule
