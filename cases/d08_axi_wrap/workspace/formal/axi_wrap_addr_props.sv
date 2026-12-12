module axi_wrap_addr_props (input [11:0] start_addr, input [1:0] len_sel, input [3:0] beat);
    wire [11:0] a0, ab, an;
    axi_wrap_addr first (.start_addr(start_addr), .len_sel(len_sel), .beat(4'd0), .addr(a0));
    axi_wrap_addr this_ (.start_addr(start_addr), .len_sel(len_sel), .beat(beat), .addr(ab));
    axi_wrap_addr next_ (.start_addr(start_addr), .len_sel(len_sel), .beat(beat + 4'd1), .addr(an));
    wire [4:0]  beats = 5'd2 << len_sel;
    wire [12:0] bytes = {6'd0, beats, 2'b00};                     // wrap window size in bytes
    wire [12:0] base  = {1'b0, start_addr} & ~(bytes - 13'd1);    // aligned window that holds start_addr
    always @(*) if (start_addr[1:0] == 2'b00 && {1'b0, beat} < beats) begin
        assert (a0 == start_addr);                                // the first beat is the start address
        assert ({1'b0, ab} >= base && {1'b0, ab} < base + bytes); // never leaves the wrap window
        assert (ab[1:0] == 2'b00);
        if ({1'b0, beat} + 5'd1 < beats)                          // the next beat is the next word, wrapping
            assert ({1'b0, an} - base == (({1'b0, ab} - base + 13'd4) & (bytes - 13'd1)));
    end
endmodule
