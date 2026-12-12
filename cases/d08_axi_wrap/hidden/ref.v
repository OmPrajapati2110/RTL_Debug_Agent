// Address of beat `beat` in an AXI WRAP burst of 4-byte beats. len_sel: 0 = 2 beats, 1 = 4, 2 = 8, 3 = 16.
// The burst wraps inside the aligned window of (beats * 4) bytes that contains start_addr.
// Inputs follow the AXI rules for WRAP: start_addr is 4-byte aligned and beat < number of beats.
module axi_wrap_addr_ref (
    input  wire [11:0] start_addr,
    input  wire [1:0]  len_sel,
    input  wire [3:0]  beat,
    output wire [11:0] addr
);
    wire [3:0] wmask = (len_sel == 2'd0) ? 4'b0001 :
                       (len_sel == 2'd1) ? 4'b0011 :
                       (len_sel == 2'd2) ? 4'b0111 : 4'b1111;   // beats - 1
    wire [3:0] idx = start_addr[5:2];         // word index of the first beat
    wire [3:0] off = (idx + beat) & wmask;    // word position inside the wrap window
    assign addr = {start_addr[11:6], (idx & ~wmask) | off, 2'b00};
endmodule
