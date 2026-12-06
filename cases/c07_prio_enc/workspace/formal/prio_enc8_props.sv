module prio_enc8_props (input [7:0] req);
    wire [2:0] idx; wire valid;
    prio_enc8 dut (.req(req), .idx(idx), .valid(valid));
    always @(*) begin
        assert (valid == (req != 8'd0));
        if (valid) assert (req[idx]);                          // the winner is a real request
        if (valid) assert ((req >> idx) == 8'd1);              // and no higher-index request exists
    end
endmodule
