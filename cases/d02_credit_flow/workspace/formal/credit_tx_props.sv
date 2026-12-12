module credit_tx_props (input clk, input rst, input flit_valid, input credit_return);
    wire send; wire [3:0] credits;
    credit_tx dut (.clk(clk), .rst(rst), .flit_valid(flit_valid), .credit_return(credit_return), .send(send), .credits(credits));
    reg f_past_valid = 1'b0;
    always @(posedge clk) f_past_valid <= 1'b1;
    initial assume (rst);

    // flits sent whose buffer has not been freed yet. No assumption on the receiver: a return when no credit is
    // owed is spurious and must be ignored ("returns beyond 8 credits are ignored")
    reg [3:0] f_out;
    wire f_ret = credit_return && (send || f_out != 4'd0);
    always @(posedge clk) f_out <= rst ? 4'd0 : f_out + {3'd0, send} - {3'd0, f_ret};
    always @(*) if (f_past_valid) begin
        assert (credits + f_out == 4'd8);              // credits are never lost or created
        assert (credits <= 4'd8);
        assert (send == (flit_valid && credits != 4'd0));
    end
endmodule
