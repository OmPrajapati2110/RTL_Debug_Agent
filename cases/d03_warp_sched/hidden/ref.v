// Issue scheduler for 4 warps. Every cycle it issues one warp whose ready bit is set, round-robin:
// the search starts at the warp after the one issued last, so a warp that stays ready issues
// within 4 cycles. issue is one-hot (zero when no warp is ready); issue_id is its index.
module warp_sched_ref (
    input  wire       clk,
    input  wire       rst,
    input  wire [3:0] ready,
    output reg  [3:0] issue,
    output reg  [1:0] issue_id
);
    reg [1:0] last;     // warp issued most recently
    reg [1:0] cand;
    integer k;
    always @(*) begin
        issue = 4'b0000; issue_id = last;
        for (k = 4; k >= 1; k = k - 1) begin      // offset 1 is checked last, so it has the highest priority
            cand = last + k[1:0];
            if (ready[cand]) begin issue = 4'b0001 << cand; issue_id = cand; end
        end
    end
    always @(posedge clk) begin
        if (rst) last <= 2'd3;
        else if (issue != 4'b0000) last <= issue_id;
    end
endmodule
