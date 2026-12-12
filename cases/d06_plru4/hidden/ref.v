// Tree pseudo-LRU for one 4-way cache set. The 3 PLRU bits live in the tag RAM; this block computes the
// victim from the current bits and the bits to write back after an access (hit or fill) to `way`.
//   bits[0]: 0 = victim among ways 0/1, 1 = victim among ways 2/3
//   bits[1]: 0 = way 0, 1 = way 1          bits[2]: 0 = way 2, 1 = way 3
// After an access, both bits on the path to `way` point away from it.
module plru4_ref (
    input  wire [2:0] bits,
    input  wire       access,
    input  wire [1:0] way,
    output wire [1:0] victim,
    output reg  [2:0] next_bits
);
    assign victim = bits[0] ? (bits[2] ? 2'd3 : 2'd2) : (bits[1] ? 2'd1 : 2'd0);
    always @(*) begin
        next_bits = bits;
        if (access) begin
            case (way)
                2'd0: begin next_bits[0] = 1'b1; next_bits[1] = 1'b1; end
                2'd1: begin next_bits[0] = 1'b1; next_bits[1] = 1'b0; end
                2'd2: begin next_bits[0] = 1'b0; next_bits[2] = 1'b1; end
                2'd3: begin next_bits[0] = 1'b0; next_bits[2] = 1'b0; end
            endcase
        end
    end
endmodule
