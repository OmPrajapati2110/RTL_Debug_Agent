module fifo8_props (input clk, input rst, input in_valid, input [7:0] in_data, input out_ready);
    wire in_ready, out_valid; wire [7:0] out_data; wire [3:0] count;
    fifo8 dut (.clk(clk), .rst(rst), .in_valid(in_valid), .in_data(in_data), .in_ready(in_ready),
               .out_valid(out_valid), .out_data(out_data), .out_ready(out_ready), .count(count));
    reg f_past_valid = 1'b0;
    always @(posedge clk) f_past_valid <= 1'b1;
    initial assume (rst);

    // scoreboard: words accepted by a handshake minus words delivered
    reg [3:0] f_count;
    always @(posedge clk)
        f_count <= rst ? 4'd0 : f_count + {3'd0, in_valid && in_ready} - {3'd0, out_valid && out_ready};
    always @(*) if (f_past_valid) begin
        assert (count == f_count);                  // every accepted word is stored, none is invented
        assert (count <= 4'd8);
        assert (out_valid == (count != 4'd0));
        assert (in_ready == (count != 4'd8 || out_ready));
    end
endmodule
