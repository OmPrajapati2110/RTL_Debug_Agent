`timescale 1ns/1ps
module tb;
    reg [2:0] bits; reg [1:0] way; wire [1:0] v_now, v_after, v_idle; wire [2:0] nb, nb2, idle;
    integer errors = 0, b, w; reg [1:0] exp;
    plru4 now   (.bits(bits), .access(1'b1), .way(way), .victim(v_now), .next_bits(nb));
    plru4 after (.bits(nb), .access(1'b0), .way(way), .victim(v_after), .next_bits(nb2));
    plru4 hold  (.bits(bits), .access(1'b0), .way(way), .victim(v_idle), .next_bits(idle));
    initial begin
        for (b = 0; b < 8; b = b + 1) begin
            for (w = 0; w < 4; w = w + 1) begin
                bits = b; way = w; #1;
                exp = bits[0] ? (bits[2] ? 2'd3 : 2'd2) : (bits[1] ? 2'd1 : 2'd0);
                if (v_now !== exp) begin errors = errors + 1; $display("bits=%b victim=%0d expected %0d", bits, v_now, exp); end
                if (v_after === way) begin errors = errors + 1; $display("bits=%b: way %0d is the victim right after its access", bits, way); end
                if (idle !== bits) begin errors = errors + 1; $display("bits=%b changed without an access", bits); end
            end
        end
    if (errors == 0) $display("TEST PASSED");
    else $display("TEST FAILED: %0d errors", errors);
    $finish;
    end
endmodule
