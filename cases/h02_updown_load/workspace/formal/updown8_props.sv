module updown8_props (input clk, input rst, input load, input en, input up, input [7:0] din);
    wire [7:0] q;
    updown8 dut (.clk(clk), .rst(rst), .load(load), .en(en), .up(up), .din(din), .q(q));
    reg f_past_valid = 1'b0;
    always @(posedge clk) f_past_valid <= 1'b1;
    initial assume (rst);

    reg [7:0] pq, pdin; reg prst, pload, pen, pup;
    always @(posedge clk) begin pq <= q; pdin <= din; prst <= rst; pload <= load; pen <= en; pup <= up; end
    always @(posedge clk) if (f_past_valid) begin
        if (prst) assert (q == 8'd0);
        else if (pload) assert (q == pdin);               // load has priority over counting
        else if (pen) assert (q == (pup ? pq + 8'd1 : pq - 8'd1));
        else assert (q == pq);
    end
endmodule
