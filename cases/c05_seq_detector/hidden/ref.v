// Mealy detector for 1011 with overlap. detect is high in the cycle the final 1 is on x.
module seq1011_ref (
    input  wire clk,
    input  wire rst,
    input  wire x,
    output wire detect
);
    localparam S0 = 2'd0,  // no prefix
               S1 = 2'd1,  // seen 1
               S2 = 2'd2,  // seen 10
               S3 = 2'd3;  // seen 101
    reg [1:0] state, next;
    always @* begin
        case (state)
            S0: next = x ? S1 : S0;
            S1: next = x ? S1 : S2;
            S2: next = x ? S3 : S0;
            S3: next = x ? S1 : S2;
            default: next = S0;
        endcase
    end
    always @(posedge clk) begin
        if (rst) state <= S0;
        else     state <= next;
    end
    assign detect = (state == S3) && x;
endmodule
