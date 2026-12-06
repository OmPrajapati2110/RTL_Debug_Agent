module delay3_ref (
    input  wire       clk,
    input  wire       rst,
    input  wire [7:0] d,
    output wire [7:0] q
);
    reg [7:0] s1, s2, s3;
    always @(posedge clk) begin
        if (rst) begin
            s1 <= 8'd0; s2 <= 8'd0; s3 <= 8'd0;
        end else begin
            s1 <= d;
            s2 <= s1;
            s3 <= s2;
        end
    end
    assign q = s3;
endmodule
