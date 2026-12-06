// 4-entry synchronous FIFO, show-ahead (dout is the oldest entry). Push when full and pop when empty are ignored.
module fifo4_ref (
    input  wire       clk,
    input  wire       rst,
    input  wire       push,
    input  wire       pop,
    input  wire [7:0] din,
    output wire [7:0] dout,
    output wire       full,
    output wire       empty,
    output reg  [2:0] count
);
    reg [7:0] mem [0:3];
    reg [1:0] wp, rp;
    wire do_push = push && !full;
    wire do_pop  = pop && !empty;
    always @(posedge clk) begin
        if (rst) begin
            wp <= 2'd0; rp <= 2'd0; count <= 3'd0;
        end else begin
            if (do_push) begin mem[wp] <= din; wp <= wp + 2'd1; end
            if (do_pop) rp <= rp + 2'd1;
            count <= count + {2'b0, do_push} - {2'b0, do_pop};
        end
    end
    assign dout  = mem[rp];
    assign full  = (count == 3'd4);
    assign empty = (count == 3'd0);
endmodule
