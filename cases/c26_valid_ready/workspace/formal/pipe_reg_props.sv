module pipe_reg_props (input clk, input rst, input in_valid, input [7:0] in_data, input out_ready);
    wire out_valid, in_ready; wire [7:0] out_data;
    pipe_reg dut (.clk(clk), .rst(rst), .in_valid(in_valid), .in_data(in_data), .out_ready(out_ready),
                  .out_valid(out_valid), .out_data(out_data), .in_ready(in_ready));
    reg f_past_valid = 1'b0;
    always @(posedge clk) f_past_valid <= 1'b1;
    initial assume (rst);

    reg pv, pr, prst; reg [7:0] pd;
    always @(posedge clk) begin pv <= out_valid; pr <= out_ready; pd <= out_data; prst <= rst; end
    always @(*) if (f_past_valid && !out_valid) assert (in_ready);          // an empty register always accepts
    always @(posedge clk) if (f_past_valid && !prst && pv && !pr) begin
        assert (out_valid);                                                 // stalled data is not lost
        assert (out_data == pd);                                            // and stays stable
    end
    // NOT CHECKED: that a taken beat leaves, so a register that repeats one beat forever still proves
    // NOT CHECKED: that a full register accepts a new beat while its old one leaves (full throughput)
    // NOT CHECKED: out_data while out_valid = 0 (no beat is on the output then)
endmodule
