module secded_dec_props (input [7:0] d, input [3:0] pos1, input [3:0] pos2, input two);
    wire [12:0] cw;
    secded_enc enc (.data(d), .cw(cw));
    wire [12:0] rx = cw ^ (13'd1 << pos1) ^ (two ? (13'd1 << pos2) : 13'd0);
    wire [7:0] d0, d1; wire s0, s1, e0, e1;
    secded_dec clean (.cw(cw), .data(d0), .single_err(s0), .double_err(e0));
    secded_dec upset (.cw(rx), .data(d1), .single_err(s1), .double_err(e1));
    wire legal = pos1 < 4'd13 && pos2 < 4'd13 && pos2 != pos1;     // the flipped bits lie inside the word
    always @(*) begin
        assert (d0 == d && !s0 && !e0);                      // a clean word decodes unchanged
        if (legal && !two) assert (d1 == d && s1 && !e1);    // every single-bit upset is corrected
        if (legal && two)  assert (e1 && !s1);               // every double-bit upset is detected
    end
endmodule
