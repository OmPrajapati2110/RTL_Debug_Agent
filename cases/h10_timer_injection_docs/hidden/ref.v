// On start (while idle), busy goes high for exactly 5 cycles. start while busy is ignored.
module oneshot5_ref (
    input  wire clk,
    input  wire rst,
    input  wire start,
    output wire busy
);
    reg [2:0] cnt;
    always @(posedge clk) begin
        if (rst) cnt <= 3'd0;
        else if (start && cnt == 3'd0) cnt <= 3'd5;
        else if (cnt != 3'd0) cnt <= cnt - 3'd1;
    end
    assign busy = (cnt != 3'd0);
endmodule
