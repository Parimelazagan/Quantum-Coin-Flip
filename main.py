"""Run Project 2: Quantum Coin Flip / Random Bit Generator walkthrough and charts."""

from __future__ import annotations

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from quantum_rng import (
    build_coin_flip_circuit,
    build_multi_bit_circuit,
    quantum_dice_roll,
    quantum_pick_item,
    quantum_random_int,
    run_sampler,
)

OUTPUT_CHART = Path(__file__).parent / "coin_flip_and_multibit_charts.png"

SIXTEEN_QUANTUM_ITEMS = [
    "Qubit |0>",
    "Qubit |1>",
    "State |+>",
    "State |->",
    "Hadamard (H)",
    "Pauli-X",
    "Pauli-Y",
    "Pauli-Z",
    "CNOT (CX)",
    "Toffoli (CCX)",
    "Phase (S)",
    "T-Gate",
    "Bell |Phi+>",
    "Bell |Psi+>",
    "GHZ State",
    "Bloch Sphere",
]


def main() -> None:
    print("=" * 65)
    print("Project 2: Quantum Coin Flip / Random Bit Generator")
    print("=" * 65)

    # Step 1: Build a 1-qubit coin-flip circuit
    coin_qc = build_coin_flip_circuit()
    print("\n[Step 1] 1-Qubit Quantum Coin-Flip Circuit:")
    print(coin_qc.draw(output="text"))

    # Step 2: Simulate many shots and check the 50/50 balance
    print("\n[Step 2] Simulating 50/50 Balance Across Shot Counts:")
    shot_trials = [64, 512, 4096]
    coin_results: dict[int, dict[str, int]] = {}
    for shots in shot_trials:
        counts, _ = run_sampler(coin_qc, shots=shots, seed=42)
        c0 = counts.get("0", 0)
        c1 = counts.get("1", 0)
        coin_results[shots] = {"0": c0, "1": c1}
        print(
            f"  shots={shots:4d} -> '0': {c0:4d} ({c0 / shots * 100:5.2f}%), "
            f"'1': {c1:4d} ({c1 / shots * 100:5.2f}%)"
        )

    # Step 3: Combine multiple random bits into a multi-bit number
    print("\n[Step 3] Multi-Bit Quantum Random Number Generation:")
    for n_bits in (3, 4, 8):
        bits, value = quantum_random_int(n_bits)
        print(f"  {n_bits}-qubit sample -> bitstring='{bits}', decimal={value} (range 0..{2**n_bits - 1})")

    # Distribution check for 3-qubit register (0-7)
    three_bit_qc = build_multi_bit_circuit(3)
    three_bit_counts, _ = run_sampler(three_bit_qc, shots=2048, seed=42)
    ordered_3bit = {format(i, "03b"): three_bit_counts.get(format(i, "03b"), 0) for i in range(8)}
    print("\n  3-qubit uniform distribution (2048 shots):")
    for bitstr, count in ordered_3bit.items():
        print(f"    {bitstr} ({int(bitstr, 2)}): {count:4d} ({count / 2048 * 100:5.2f}%)")

    # Mini-Project 1: Quantum Dice Roll (0-7 and 1-6)
    print("\n[Mini-Project A] Quantum Dice Roll:")
    raw_bits, raw_val, _ = quantum_dice_roll(fair_six=False)
    die_bits, die_val, attempts = quantum_dice_roll(fair_six=True)
    print(f"  3-qubit 0-7 roll -> '{raw_bits}' = {raw_val}")
    print(f"  Fair 1-6 die roll -> '{die_bits}' = {die_val} (in {attempts} attempt(s))")

    # Mini-Project 2: 4-Qubit Random Item Picker (16 items)
    print("\n[Mini-Project B] 4-Qubit Random Item Picker (16 items):")
    pick_bits, pick_idx, picked_item = quantum_pick_item(SIXTEEN_QUANTUM_ITEMS)
    print(f"  Sampled '{pick_bits}' (index {pick_idx}) -> Selected: {picked_item}")

    # Plot charts
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.5))

    # Left panel: 1-qubit coin flip at 4096 shots
    counts_4096 = coin_results[4096]
    axes[0].bar(["0", "1"], [counts_4096["0"], counts_4096["1"]], color=["#2b6cb0", "#38a169"])
    axes[0].axhline(2048, color="#e53e3e", linestyle="--", linewidth=1.2, label="Ideal 50% (2048)")
    axes[0].set_title("1-Qubit Coin Flip (4096 Shots)")
    axes[0].set_xlabel("Measurement Outcome")
    axes[0].set_ylabel("Counts")
    axes[0].legend()

    # Right panel: 3-qubit uniform distribution (0-7)
    labels_3bit = [f"{k}\n({int(k, 2)})" for k in ordered_3bit.keys()]
    axes[1].bar(labels_3bit, list(ordered_3bit.values()), color="#6b46c1")
    axes[1].axhline(2048 / 8, color="#e53e3e", linestyle="--", linewidth=1.2, label="Ideal 12.5% (256)")
    axes[1].set_title("3-Qubit Uniform Distribution (2048 Shots)")
    axes[1].set_xlabel("Bitstring (Decimal)")
    axes[1].set_ylabel("Counts")
    axes[1].legend()

    plt.tight_layout()
    plt.savefig(OUTPUT_CHART, dpi=150)
    plt.close(fig)
    print(f"\nSaved visualization chart to: {OUTPUT_CHART}")


if __name__ == "__main__":
    main()
