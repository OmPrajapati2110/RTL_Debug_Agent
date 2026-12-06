module clamp50_props (input [7:0] a);
    wire [7:0] y;
    clamp50 dut (.a(a), .y(y));
    always @(*) begin
        assert ($signed(y) <= 8'sd50 && $signed(y) >= -8'sd50);
        if ($signed(a) <= 8'sd50 && $signed(a) >= -8'sd50) assert (y == a);
        if ($signed(a) > 8'sd50) assert (y == 8'd50);
        if ($signed(a) < -8'sd50) assert ($signed(y) == -8'sd50);
    end
endmodule
