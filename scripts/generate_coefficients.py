
"""
FPGA DSP Project
16-Tap FIR Low-Pass Filter
Coefficient Generation and Verification

Target:
    Sampling frequency = 48 kHz
    Cutoff frequency   = 8 kHz
    Number of taps     = 16
    Window             = Hamming
    Coefficient format = Signed Q1.15
"""

from pathlib import Path
import csv

import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import firwin, freqz


# ============================================================
# 1. PROJECT CONFIGURATION
# ============================================================

FS = 48000
FC = 8000
NUM_TAPS = 16

WINDOW = "hamming"

COEFF_WIDTH = 16
FRACTIONAL_BITS = 15
SCALE = 2 ** FRACTIONAL_BITS

# Project directory
ROOT = Path(__file__).resolve().parents[1]

DOCS_DIR = ROOT / "docs"
RESULTS_DIR = ROOT / "results"

DOCS_DIR.mkdir(exist_ok=True)
RESULTS_DIR.mkdir(exist_ok=True)


# ============================================================
# 2. GENERATE FLOATING-POINT FIR COEFFICIENTS
# ============================================================

coeff_float = firwin(
    numtaps=NUM_TAPS,
    cutoff=FC,
    fs=FS,
    window=WINDOW,
    pass_zero="lowpass",
    scale=True
)

print("\nFLOATING-POINT COEFFICIENTS")
print("-" * 55)

for index, coefficient in enumerate(coeff_float):
    print(f"h[{index:2d}] = {coefficient: .10f}")


# ============================================================
# 3. QUANTIZE INTO SIGNED Q1.15
# ============================================================

coeff_integer = np.rint(
    coeff_float * SCALE
).astype(np.int64)

# Check signed 16-bit range
minimum = -(2 ** (COEFF_WIDTH - 1))
maximum = (2 ** (COEFF_WIDTH - 1)) - 1

if np.any(coeff_integer < minimum) or np.any(
    coeff_integer > maximum
):
    raise ValueError("Coefficient exceeds signed 16-bit range!")


# Convert signed integers into 16-bit two's-complement hex
coeff_hex = [
    f"{int(value) & 0xFFFF:04X}"
    for value in coeff_integer
]


# ============================================================
# 4. DISPLAY COEFFICIENT TABLE
# ============================================================

print("\nQUANTIZED Q1.15 COEFFICIENTS")
print("-" * 65)
print(f"{'Tap':<8}{'Decimal':<15}{'Hexadecimal':<15}")

for index, (decimal, hexadecimal) in enumerate(
    zip(coeff_integer, coeff_hex)
):
    print(
        f"{index:<8}{int(decimal):<15}{hexadecimal:<15}"
    )


# ============================================================
# 5. NUMERICAL VERIFICATION
# ============================================================

coeff_reconstructed = coeff_integer / SCALE

quantization_error = (
    coeff_reconstructed - coeff_float
)

print("\nNUMERICAL VERIFICATION")
print("-" * 55)

print("Floating-point coefficient sum:",
      np.sum(coeff_float))

print("Quantized coefficient sum:",
      np.sum(coeff_integer))

print("Quantized DC gain:",
      np.sum(coeff_reconstructed))

print("Maximum quantization error:",
      np.max(np.abs(quantization_error)))

print("Coefficient symmetry:",
      np.allclose(coeff_float, coeff_float[::-1]))

print("Quantized symmetry:",
      np.array_equal(coeff_integer, coeff_integer[::-1]))


# ============================================================
# 6. GENERATE FREQUENCY RESPONSE
# ============================================================

freq_float, response_float = freqz(
    coeff_float,
    worN=8192,
    fs=FS
)

freq_fixed, response_fixed = freqz(
    coeff_reconstructed,
    worN=8192,
    fs=FS
)

# Avoid log10(0)
magnitude_float = 20 * np.log10(
    np.maximum(np.abs(response_float), 1e-12)
)

magnitude_fixed = 20 * np.log10(
    np.maximum(np.abs(response_fixed), 1e-12)
)

plt.figure(figsize=(10, 6))

plt.plot(
    freq_float,
    magnitude_float,
    label="Floating-point coefficients"
)

plt.plot(
    freq_fixed,
    magnitude_fixed,
    "--",
    label="Quantized Q1.15 coefficients"
)

plt.axvline(
    FC,
    linestyle=":",
    label="Cutoff frequency"
)

plt.title("16-Tap FIR Low-Pass Filter Frequency Response")
plt.xlabel("Frequency (Hz)")
plt.ylabel("Magnitude (dB)")
plt.grid(True)
plt.legend()
plt.xlim(0, FS / 2)

plt.tight_layout()

plt.savefig(
    RESULTS_DIR / "fir_frequency_response.png",
    dpi=300
)

plt.show()


# ============================================================
# 7. PLOT IMPULSE RESPONSE / COEFFICIENTS
# ============================================================

plt.figure(figsize=(10, 5))

plt.stem(
    range(NUM_TAPS),
    coeff_float
)

plt.title("16-Tap FIR Filter Coefficients")
plt.xlabel("Tap Index")
plt.ylabel("Coefficient Value")
plt.grid(True)

plt.tight_layout()

plt.savefig(
    RESULTS_DIR / "fir_coefficients.png",
    dpi=300
)

plt.show()


# ============================================================
# 8. EXPORT CSV
# ============================================================

csv_path = RESULTS_DIR / "fir_coefficients.csv"

with open(csv_path, "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow([
        "Tap",
        "Floating Point",
        "Q1.15 Decimal",
        "Q1.15 Hexadecimal"
    ])

    for index in range(NUM_TAPS):

        writer.writerow([
            index,
            f"{coeff_float[index]:.12f}",
            int(coeff_integer[index]),
            coeff_hex[index]
        ])


# ============================================================
# 9. EXPORT VERILOG MEMORY FILE
# ============================================================

mem_path = RESULTS_DIR / "fir_coefficients.mem"

with open(mem_path, "w") as file:

    for hexadecimal in coeff_hex:
        file.write(hexadecimal + "\n")


# ============================================================
# 10. GENERATE DOCUMENTATION
# ============================================================

doc_path = DOCS_DIR / "COEFFICIENTS.md"

with open(doc_path, "w") as file:

    file.write("# FIR Filter Coefficient Design\n\n")

    file.write("## Filter Configuration\n\n")

    file.write(f"- Sampling frequency: {FS} Hz\n")
    file.write(f"- Cutoff frequency: {FC} Hz\n")
    file.write(f"- Number of taps: {NUM_TAPS}\n")
    file.write(f"- Window: {WINDOW}\n")
    file.write("- Coefficient format: Signed Q1.15\n\n")

    file.write("## Coefficient Table\n\n")

    file.write(
        "| Tap | Floating Point | Q1.15 Decimal | Hexadecimal |\n"
    )

    file.write(
        "|---:|---:|---:|---:|\n"
    )

    for index in range(NUM_TAPS):

        file.write(
            f"| {index} | {coeff_float[index]:.8f} "
            f"| {int(coeff_integer[index])} "
            f"| {coeff_hex[index]} |\n"
        )

    file.write("\n## Verification Results\n\n")

    file.write(
        f"- Floating-point coefficient sum: "
        f"{np.sum(coeff_float):.12f}\n"
    )

    file.write(
        f"- Quantized coefficient sum: "
        f"{np.sum(coeff_integer)}\n"
    )

    file.write(
        f"- Maximum quantization error: "
        f"{np.max(np.abs(quantization_error)):.12e}\n"
    )

    file.write(
        f"- Floating-point symmetry: "
        f"{np.allclose(coeff_float, coeff_float[::-1])}\n"
    )

    file.write(
        f"- Quantized symmetry: "
        f"{np.array_equal(coeff_integer, coeff_integer[::-1])}\n"
    )


# ============================================================
# 11. COMPLETION MESSAGE
# ============================================================

print("\n" + "=" * 55)
print("FIR COEFFICIENT GENERATION COMPLETED")
print("=" * 55)

print("\nGenerated files:")

print("1.", csv_path)
print("2.", mem_path)
print("3.", doc_path)

print("4.", RESULTS_DIR / "fir_frequency_response.png")
print("5.", RESULTS_DIR / "fir_coefficients.png")

print("\nReview all results before accepting the design.")
