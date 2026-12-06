// 4-bit Gray-code counter: an internal binary count b, output g = b ^ (b >> 1).
module gray_cnt4_ref (
    input  wire       clk,
    input  wire       rst,
    input  wire       en,
    output wire [3:0] g
);
    reg [3:0] b;
    always @(posedge clk) begin
        if (rst) b <= 4'd0;
        else if (en) b <= b + 4'd1;
    end
    assign g = b ^ (b >> 1);
endmodule
