// Register scoreboard_ref for an in-order issue stage (8 registers).
// busy[r] is 1 while an issued instruction's write to register r has not been written back.
// An instruction may issue only if neither source register is busy (RAW hazard); otherwise stall.
// Issuing marks the destination busy; a write-back clears its register. If an instruction issues in the
// same cycle as the write-back of its destination register, the register stays busy (the new write is pending).
module scoreboard_ref (
    input  wire       clk,
    input  wire       rst,
    input  wire       issue_valid,
    input  wire [2:0] src_a,
    input  wire [2:0] src_b,
    input  wire [2:0] dst,
    input  wire       wb_valid,
    input  wire [2:0] wb_reg,
    output wire       stall,
    output reg  [7:0] busy
);
    assign stall = issue_valid && (busy[src_a] || busy[src_b]);
    wire       do_issue = issue_valid && !stall;
    wire [7:0] set_mask = do_issue ? (8'd1 << dst) : 8'd0;
    wire [7:0] clr_mask = wb_valid ? (8'd1 << wb_reg) : 8'd0;
    always @(posedge clk) begin
        if (rst) busy <= 8'd0;
        else     busy <= (busy & ~clr_mask) | set_mask;
    end
endmodule
