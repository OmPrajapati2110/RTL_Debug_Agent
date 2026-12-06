module cmp8_props (input [7:0] a, b);
    wire eq, gt, lt;
    cmp8 dut (.a(a), .b(b), .eq(eq), .gt(gt), .lt(lt));
    always @(*) begin
        assert (eq == (a == b));
        assert (gt == (a > b));
        assert (lt == (a < b));
        assert (eq + gt + lt == 1);
    end
endmodule
