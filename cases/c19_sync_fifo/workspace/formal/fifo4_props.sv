module fifo4_props (input clk, input rst, input push, input pop, input [7:0] din);
    wire [7:0] dout; wire full, empty; wire [2:0] count;
    fifo4 dut (.clk(clk), .rst(rst), .push(push), .pop(pop), .din(din), .dout(dout), .full(full), .empty(empty), .count(count));
    reg f_past_valid = 1'b0;
    always @(posedge clk) f_past_valid <= 1'b1;
    initial assume (rst);

    reg [2:0] pc; reg prst, ppush, ppop;
    always @(posedge clk) begin pc <= count; prst <= rst; ppush <= push; ppop <= pop; end
    always @(*) if (f_past_valid) begin
        assert (count <= 3'd4);
        assert (full == (count == 3'd4));          // full only when all 4 entries hold data
        assert (empty == (count == 3'd0));
    end
    always @(posedge clk) if (f_past_valid && !prst) begin
        if (ppush && !ppop && pc < 3'd4) assert (count == pc + 3'd1);   // a push with room is never dropped
    end
endmodule
