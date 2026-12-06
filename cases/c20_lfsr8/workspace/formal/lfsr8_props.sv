module lfsr8_props (input clk, input rst, input en);
    wire [7:0] q;
    lfsr8 dut (.clk(clk), .rst(rst), .en(en), .q(q));
    reg f_past_valid = 1'b0;
    always @(posedge clk) f_past_valid <= 1'b1;
    initial assume (rst);

    reg [7:0] pq; reg prst, pen;
    always @(posedge clk) begin pq <= q; prst <= rst; pen <= en; end
    always @(posedge clk) if (f_past_valid) begin
        if (prst) assert (q == 8'h01);
        else if (pen) assert (q == {pq[6:0], pq[7] ^ pq[5] ^ pq[4] ^ pq[3]});
        else assert (q == pq);
    end
endmodule
