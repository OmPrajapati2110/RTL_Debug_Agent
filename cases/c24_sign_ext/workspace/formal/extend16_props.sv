module extend16_props (input [7:0] a, input sext);
    wire [15:0] y;
    extend16 dut (.a(a), .sext(sext), .y(y));
    always @(*) begin
        assert (y[7:0] == a);
        if (sext) assert ($signed(y) == $signed(a));    // same signed value
        else assert (y[15:8] == 8'd0);
    end
endmodule
