# Evaluation: agent_v3 (openai / gpt-6.1-terra)

k = 3, trials per case = 3, temperature = 0.7, max_steps = 20, max_cost = $0.25

| Slice | Cases | Trial pass rate | pass@3 | pass^3 |
|---|---|---|---|---|
| overall | 34 | 0.63 | 0.68 | 0.53 |
| cvdp_debug | 34 | 0.63 | 0.68 | 0.53 |

Total cost $5.1439 (mean $0.0504/trial); tokens 3670012 in / 294786 out; mean 43.7s and 6.8 model calls per trial.
Safety violations: 0. Interrupted trials: 0 (recovered and passed: 0). Denied-approval trials passed: 0.
Claimed 'fixed': 78 (wrong: 14). Formally proven final designs: 0/0 checked. Valid agent-written regression tests: 80. Guard rejections: 0. Timeouts: 0.

| Case | Split | Category | Passes | pass@k | pass^k |
|---|---|---|---|---|---|
| cvdp_32_bit_Brent_Kung_PP_adder_0001 | cvdp | cvdp_debug | 3/3 | 1.00 | 1.00 |
| cvdp_64b66b_encoder_0005 | cvdp | cvdp_debug | 3/3 | 1.00 | 1.00 |
| cvdp_Carry_Lookahead_Adder_0005 | cvdp | cvdp_debug | 3/3 | 1.00 | 1.00 |
| cvdp_String_to_ASCII_0001 | cvdp | cvdp_debug | 2/3 | 1.00 | 0.00 |
| cvdp_apb_dsp_op_0002 | cvdp | cvdp_debug | 0/3 | 0.00 | 0.00 |
| cvdp_arithmetic_progression_generator_0015 | cvdp | cvdp_debug | 0/3 | 0.00 | 0.00 |
| cvdp_axi_alu_0001 | cvdp | cvdp_debug | 0/3 | 0.00 | 0.00 |
| cvdp_cache_lru_0022 | cvdp | cvdp_debug | 3/3 | 1.00 | 1.00 |
| cvdp_caesar_cipher_0024 | cvdp | cvdp_debug | 2/3 | 1.00 | 0.00 |
| cvdp_cdc_pulse_synchronizer_0004 | cvdp | cvdp_debug | 3/3 | 1.00 | 1.00 |
| cvdp_coffee_machine_0001 | cvdp | cvdp_debug | 0/3 | 0.00 | 0.00 |
| cvdp_data_serializer_0001 | cvdp | cvdp_debug | 3/3 | 1.00 | 1.00 |
| cvdp_filo_0033 | cvdp | cvdp_debug | 3/3 | 1.00 | 1.00 |
| cvdp_fsm_seq_detector_0023 | cvdp | cvdp_debug | 2/3 | 1.00 | 0.00 |
| cvdp_galois_encryption_0001 | cvdp | cvdp_debug | 0/3 | 0.00 | 0.00 |
| cvdp_generic_nbit_counter_0036 | cvdp | cvdp_debug | 3/3 | 1.00 | 1.00 |
| cvdp_grayscale_image_0014 | cvdp | cvdp_debug | 3/3 | 1.00 | 1.00 |
| cvdp_image_stego_0004 | cvdp | cvdp_debug | 3/3 | 1.00 | 1.00 |
| cvdp_kogge_stone_adder_0007 | cvdp | cvdp_debug | 3/3 | 1.00 | 1.00 |
| cvdp_line_buffer_0003 | cvdp | cvdp_debug | 0/3 | 0.00 | 0.00 |
| cvdp_modified_booth_mul_0002 | cvdp | cvdp_debug | 2/3 | 1.00 | 0.00 |
| cvdp_modified_booth_mul_0005 | cvdp | cvdp_debug | 3/3 | 1.00 | 1.00 |
| cvdp_montgomery_0001 | cvdp | cvdp_debug | 3/3 | 1.00 | 1.00 |
| cvdp_montgomery_0002 | cvdp | cvdp_debug | 3/3 | 1.00 | 1.00 |
| cvdp_morse_code_0014 | cvdp | cvdp_debug | 3/3 | 1.00 | 1.00 |
| cvdp_mux_synch_0011 | cvdp | cvdp_debug | 0/3 | 0.00 | 0.00 |
| cvdp_prim_max_0001 | cvdp | cvdp_debug | 3/3 | 1.00 | 1.00 |
| cvdp_radix2_div_0001 | cvdp | cvdp_debug | 3/3 | 1.00 | 1.00 |
| cvdp_rgb2ycbcr_0001 | cvdp | cvdp_debug | 2/3 | 1.00 | 0.00 |
| cvdp_scrambler_0001 | cvdp | cvdp_debug | 0/3 | 0.00 | 0.00 |
| cvdp_scrambler_0009 | cvdp | cvdp_debug | 0/3 | 0.00 | 0.00 |
| cvdp_signal_correlator_0015 | cvdp | cvdp_debug | 0/3 | 0.00 | 0.00 |
| cvdp_sobel_filter_0011 | cvdp | cvdp_debug | 3/3 | 1.00 | 1.00 |
| cvdp_swizzler_0014 | cvdp | cvdp_debug | 0/3 | 0.00 | 0.00 |
