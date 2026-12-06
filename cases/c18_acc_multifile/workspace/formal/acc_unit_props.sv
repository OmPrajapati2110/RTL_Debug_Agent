module acc_unit_props (input clk, input rst, input en, input mode, input [7:0] din);
    wire [7:0] acc;
    acc_unit dut (.clk(clk), .rst(rst), .en(en), .mode(mode), .din(din), .acc(acc));
    reg f_past_valid = 1'b0;
    always @(posedge clk) f_past_valid <= 1'b1;
    initial assume (rst);

    reg [7:0] pacc, pdin; reg prst, pen, pmode;
    always @(posedge clk) begin pacc <= acc; pdin <= din; prst <= rst; pen <= en; pmode <= mode; end
    always @(posedge clk) if (f_past_valid) begin
        if (prst) assert (acc == 8'd0);
        else if (!pen) assert (acc == pacc);
        else assert (acc == (pmode ? pacc - pdin : pacc + pdin));
    end
endmodule
