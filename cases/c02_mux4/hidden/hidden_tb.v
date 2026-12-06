`timescale 1ns/1ps
module hidden_tb;
    reg  [7:0] a;
    reg  [7:0] b;
    reg  [7:0] c;
    reg  [7:0] d;
    reg  [1:0] sel;
    wire [7:0] y_dut, y_ref;
    integer i, errors = 0;
    mux4 dut (.a(a), .b(b), .c(c), .d(d), .sel(sel), .y(y_dut));
    mux4_ref refm (.a(a), .b(b), .c(c), .d(d), .sel(sel), .y(y_ref));
    initial begin
        for (i = 0; i < 20000; i = i + 1) begin
            a = $random;
            b = $random;
            c = $random;
            d = $random;
            sel = $random;
            #1;
            if ((y_dut !== y_ref)) begin
                errors = errors + 1;
                if (errors < 6) $display("mismatch at iter %0d: y=%h/%h", i, y_dut, y_ref);
            end
        end
        if (errors == 0) $display("HIDDEN_CHECK_OK");
        else $display("HIDDEN_CHECK_FAIL %0d", errors);
        $finish;
    end
endmodule
