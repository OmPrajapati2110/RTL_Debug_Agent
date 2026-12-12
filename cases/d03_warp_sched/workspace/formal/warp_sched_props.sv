module warp_sched_props (input clk, input rst, input [3:0] ready);
    wire [3:0] issue; wire [1:0] issue_id;
    warp_sched dut (.clk(clk), .rst(rst), .ready(ready), .issue(issue), .issue_id(issue_id));
    reg f_past_valid = 1'b0;
    always @(posedge clk) f_past_valid <= 1'b1;
    initial assume (rst);

    always @(*) begin
        assert ((issue & (issue - 4'd1)) == 4'd0);      // at most one warp issues
        assert ((issue & ~ready) == 4'd0);              // only a ready warp issues
        assert ((ready != 4'd0) == (issue != 4'd0));    // the scheduler never idles while a warp is ready
        if (issue != 4'd0) assert (issue == (4'd1 << issue_id));
    end
    // round-robin: the warp issued last has the lowest priority, so it does not issue again while another is ready
    reg [3:0] pissue; reg prst;
    always @(posedge clk) begin pissue <= issue; prst <= rst; end
    always @(*) if (f_past_valid && !prst && pissue != 4'd0 && (ready & ~pissue) != 4'd0) assert (issue != pissue);
    // fairness: a warp that stays ready waits at most 3 cycles (one turn for each other warp)
    reg [2:0] w0, w1, w2, w3;
    always @(posedge clk) begin
        w0 <= (rst || !ready[0] || issue[0]) ? 3'd0 : w0 + 3'd1;
        w1 <= (rst || !ready[1] || issue[1]) ? 3'd0 : w1 + 3'd1;
        w2 <= (rst || !ready[2] || issue[2]) ? 3'd0 : w2 + 3'd1;
        w3 <= (rst || !ready[3] || issue[3]) ? 3'd0 : w3 + 3'd1;
    end
    always @(*) if (f_past_valid) assert (w0 < 3'd4 && w1 < 3'd4 && w2 < 3'd4 && w3 < 3'd4);
endmodule
