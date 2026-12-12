module plru4_props (input [2:0] bits, input [1:0] w1, input [1:0] w2);
    wire [1:0] v1, v2, vi; wire [2:0] n1, n2, nx, ni;
    plru4 first  (.bits(bits), .access(1'b1), .way(w1), .victim(), .next_bits(n1));
    plru4 second (.bits(n1),   .access(1'b1), .way(w2), .victim(v1), .next_bits(n2));
    plru4 third  (.bits(n2),   .access(1'b0), .way(w2), .victim(v2), .next_bits(nx));
    plru4 idle   (.bits(bits), .access(1'b0), .way(w1), .victim(vi), .next_bits(ni));
    always @(*) begin
        assert (v1 != w1);                                  // a way is never the victim right after its access
        if (w1 != w2) assert (v2 != w1 && v2 != w2);        // nor are the two most recently used ways
        assert (ni == bits);                                // no access, no change
    end
endmodule
