// SECDED (13,8) encoder for the memory data path. Codeword = {p, c[3:0], d[7:0]}.
// Each data bit has its own 4-bit column in the parity-check matrix H:
//   d0 0011  d1 0101  d2 0110  d3 0111  d4 1001  d5 1010  d6 1011  d7 1100
// Check bit c[j] is the XOR of the data bits whose column has bit j set; p makes the whole word even parity.
module secded_enc (
    input  wire [7:0]  data,
    output wire [12:0] cw
);
    wire [3:0] c;
    assign c[0] = data[0] ^ data[1] ^ data[3] ^ data[4] ^ data[6];
    assign c[1] = data[0] ^ data[2] ^ data[3] ^ data[5] ^ data[6];
    assign c[2] = data[1] ^ data[2] ^ data[3] ^ data[7];
    assign c[3] = data[4] ^ data[5] ^ data[6] ^ data[7];
    assign cw = {^{c, data}, c, data};
endmodule
