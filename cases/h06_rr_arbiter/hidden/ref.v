// 4-way round-robin arbiter. Search starts one past the last granted index, so a requester that
// was just served has the lowest priority next time. grant is one-hot (or zero when no request).
module rr_arb4_ref (
    input  wire       clk,
    input  wire       rst,
    input  wire [3:0] req,
    output reg  [3:0] grant
);
    reg [1:0] last, gidx, idx;
    reg found;
    integer k;
    always @* begin
        grant = 4'b0000; found = 1'b0; gidx = last;
        for (k = 1; k <= 4; k = k + 1) begin
            idx = last + k[1:0];
            if (!found && req[idx]) begin grant[idx] = 1'b1; gidx = idx; found = 1'b1; end
        end
    end
    always @(posedge clk) begin
        if (rst) last <= 2'd3;
        else if (found) last <= gidx;
    end
endmodule
