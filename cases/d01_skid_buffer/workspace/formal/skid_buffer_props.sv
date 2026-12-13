module skid_buffer_props (input clk, input rst, input in_valid, input [7:0] in_data, input out_ready);
    wire in_ready, out_valid; wire [7:0] out_data;
    skid_buffer dut (.clk(clk), .rst(rst), .in_valid(in_valid), .in_data(in_data), .in_ready(in_ready),
                     .out_valid(out_valid), .out_data(out_data), .out_ready(out_ready));
    reg f_past_valid = 1'b0;
    always @(posedge clk) f_past_valid <= 1'b1;
    initial assume (rst);

    wire in_fire = in_valid && in_ready, out_fire = out_valid && out_ready;
    // environment: the sink never stalls a valid beat for more than 5 cycles in a row
    reg [2:0] f_stall;
    always @(posedge clk) f_stall <= (rst || !out_valid || out_ready) ? 3'd0 : f_stall + 3'd1;
    always @(*) assume (f_stall < 3'd6);
    // scoreboard: beats inside the buffer, and the beat that was parked while the output stalled
    reg [1:0] f_count; reg [7:0] f_parked;
    always @(posedge clk) begin
        f_count <= rst ? 2'd0 : f_count + {1'b0, in_fire} - {1'b0, out_fire};
        if (in_fire && out_valid && !out_ready) f_parked <= in_data;
    end
    reg prst, pstall, pmoves, pfire, pfull; reg [7:0] pdata, pin;
    always @(posedge clk) begin
        prst <= rst; pstall <= out_valid && !out_ready; pmoves <= !out_valid || out_ready;
        pfire <= in_fire; pfull <= !in_ready; pdata <= out_data; pin <= in_data;
    end
    always @(*) if (f_past_valid) begin
        assert (f_count == {1'b0, out_valid} + {1'b0, !in_ready});   // no beat lost or duplicated
        if (!in_ready) assert (out_valid);                            // the skid fills only behind a valid output
    end
    always @(*) if (f_past_valid && !prst) begin
        if (pstall) assert (out_valid && out_data == pdata);          // AXI: stalled data holds
        if (pmoves && pfire && !pfull) assert (out_valid && out_data == pin);   // pass-through beat
        if (pmoves && pfull) assert (out_valid && out_data == f_parked);        // parked beat comes out next
    end
    // NOT CHECKED: a sink that stalls one beat for 6 or more cycles in a row (ruled out by the assumption above)
    // NOT CHECKED: out_data while out_valid = 0 (no beat is on the output then)
endmodule
