
# FIR Filter - Technical Specification

## 1. Project Description

Implementation of a 16-tap Finite Impulse Response (FIR)
low-pass digital filter using Verilog HDL on the
Digilent Arty A7-100T FPGA.

## 2. Functional Requirements

- Accept signed 16-bit digital input samples.
- Store previous input samples.
- Multiply samples by corresponding filter coefficients.
- Accumulate multiplication results.
- Perform rounding and saturation.
- Generate signed 16-bit filtered output samples.

## 3. Arithmetic Specification

- Input format: Signed Q1.15
- Coefficient format: Signed Q1.15
- Multiplier input width: 16 bits
- Multiplier output width: 32 bits
- Accumulator width: 40 bits
- Output width: 16 bits
- Accumulator fractional precision: 30 bits
- Output conversion: Round and saturate after shifting
  the accumulated result by 15 bits.

## 4. Initial Hardware Architecture

The first implementation will use a sequential
Multiply-Accumulate (MAC) architecture.

A single multiplier and accumulator will process
the 16 filter taps sequentially.

## 5. Verification Strategy

- Functional simulation using Verilog testbenches.
- Python reference model for numerical verification.
- Test impulse, step and sinusoidal input signals.
- Verify rounding and saturation behaviour.
- Compare hardware outputs against the reference model.

## 6. Target Platform

- Board: Digilent Arty A7-100T
- FPGA: XC7A100T
- HDL: Verilog
- Tool: AMD Vivado 2026.1

## 7. Future Improvements

- Parallel pipelined FIR architecture.
- Symmetric FIR optimization.
- DSP slice utilization analysis.
- Timing and resource utilization comparison.
