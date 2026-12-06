// Highest-index request wins.
module prio_enc8_ref (
    input  wire [7:0] req,
    output reg  [2:0] idx,
    output reg        valid
);
    integer i;
    always @* begin
        idx = 3'd0; valid = 1'b0;
        for (i = 0; i < 8; i = i + 1)
            if (req[i]) begin idx = i[2:0]; valid = 1'b1; end
    end
endmodule
