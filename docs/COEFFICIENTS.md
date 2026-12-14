# FIR Filter Coefficient Design

## Filter Configuration

- Sampling frequency: 48000 Hz
- Cutoff frequency: 8000 Hz
- Number of taps: 16
- Window: hamming
- Coefficient format: Signed Q1.15

## Coefficient Table

| Tap | Floating Point | Q1.15 Decimal | Hexadecimal |
|---:|---:|---:|---:|
| 0 | 0.00337896 | 111 | 006F |
| 1 | 0.00291848 | 96 | 0060 |
| 2 | -0.00668689 | -219 | FF25 |
| 3 | -0.02800683 | -918 | FC6A |
| 4 | -0.02661309 | -872 | FC98 |
| 5 | 0.04878378 | 1599 | 063F |
| 6 | 0.19263210 | 6312 | 18A8 |
| 7 | 0.31359349 | 10276 | 2824 |
| 8 | 0.31359349 | 10276 | 2824 |
| 9 | 0.19263210 | 6312 | 18A8 |
| 10 | 0.04878378 | 1599 | 063F |
| 11 | -0.02661309 | -872 | FC98 |
| 12 | -0.02800683 | -918 | FC6A |
| 13 | -0.00668689 | -219 | FF25 |
| 14 | 0.00291848 | 96 | 0060 |
| 15 | 0.00337896 | 111 | 006F |

## Verification Results

- Floating-point coefficient sum: 1.000000000000
- Quantized coefficient sum: 32770
- Maximum quantization error: 1.383021270276e-05
- Floating-point symmetry: True
- Quantized symmetry: True
