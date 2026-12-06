module edge_detect_ref (
    input  wire clk,
    input  wire rst,
    input  wire sig,
    output wire rise,  // sig is 1 now and was 0 last cycle
    output wire fall   // sig is 0 now and was 1 last cycle
);
    reg prev;
    always @(posedge clk) begin
        if (rst) prev <= 1'b0;
        else     prev <= sig;
    end
    assign rise =  sig & ~prev;
    assign fall = ~sig &  prev;
endmodule
