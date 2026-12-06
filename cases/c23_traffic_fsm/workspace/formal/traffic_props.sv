module traffic_props (input clk, input rst, input tick);
    wire [1:0] light;
    traffic dut (.clk(clk), .rst(rst), .tick(tick), .light(light));
    reg f_past_valid = 1'b0;
    always @(posedge clk) f_past_valid <= 1'b1;
    initial assume (rst);

    reg [1:0] pl; reg prst, ptick;
    always @(posedge clk) begin pl <= light; prst <= rst; ptick <= tick; end
    always @(posedge clk) if (f_past_valid) begin
        assert (light != 2'd3);
        if (prst) assert (light == 2'd2);
        else if (!ptick) assert (light == pl);
        else if (pl == 2'd0) assert (light == 2'd1);   // green -> yellow
        else if (pl == 2'd1) assert (light == 2'd2);   // yellow -> red, never back to green
        else if (pl == 2'd2) assert (light == 2'd0);   // red -> green
    end
endmodule
