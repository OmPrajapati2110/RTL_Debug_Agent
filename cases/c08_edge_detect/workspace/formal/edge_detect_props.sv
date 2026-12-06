module edge_detect_props (input clk, input rst, input sig);
    wire rise, fall;
    edge_detect dut (.clk(clk), .rst(rst), .sig(sig), .rise(rise), .fall(fall));
    reg f_past_valid = 1'b0;
    always @(posedge clk) f_past_valid <= 1'b1;
    initial assume (rst);

    reg p;
    always @(posedge clk) p <= rst ? 1'b0 : sig;
    always @(*) if (f_past_valid) begin
        assert (rise == (sig && !p));
        assert (fall == (!sig && p));
    end
endmodule
