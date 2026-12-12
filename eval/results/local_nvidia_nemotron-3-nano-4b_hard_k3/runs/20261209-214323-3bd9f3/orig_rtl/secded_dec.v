// SECDED (13,8) decoder, matching secded_enc. The syndrome is the XOR of the received and the recomputed
// check bits; it equals the H column of a flipped data bit, or a single 1 for a flipped check bit.
// The overall parity tells odd (single, correctable) from even (double, detected only) error counts.
//   single_err: one bit was flipped and has been corrected (data bits) or ignored (check/parity bits)
//   double_err: two bits were flipped; data is passed through uncorrected
module secded_dec (
    input  wire [12:0] cw,
    output wire [7:0]  data,
    output wire        single_err,
    output wire        double_err
);
    wire [7:0] d = cw[7:0];
    wire [3:0] c = cw[11:8];
    wire [3:0] recomputed = {d[4] ^ d[5] ^ d[6] ^ d[7],
                             d[1] ^ d[2] ^ d[3] ^ d[7],
                             d[0] ^ d[2] ^ d[3] ^ d[5] ^ d[6],
                             d[0] ^ d[1] ^ d[3] ^ d[4] ^ d[6]};
    wire [3:0] syn = c ^ recomputed;
    wire       odd = ^cw;                 // 1 when an odd number of bits flipped
    reg  [7:0] flip;
    always @(*) begin
        case (syn)
            4'b0011: flip = 8'h01;
            4'b0101: flip = 8'h02;
            4'b0110: flip = 8'h04;
            4'b0111: flip = 8'h08;
            4'b1001: flip = 8'h20;
            4'b1010: flip = 8'h10;
            4'b1011: flip = 8'h40;
            4'b1100: flip = 8'h80;
            default: flip = 8'h00;        // no error, or a check/parity bit flipped
        endcase
    end
    assign single_err = odd;
    assign double_err = !odd && (syn != 4'b0000);
    assign data = odd ? (d ^ flip) : d;
endmodule
