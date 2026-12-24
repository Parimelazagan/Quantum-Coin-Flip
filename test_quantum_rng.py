"""Unit tests for Project 2: Quantum Coin Flip / Random Bit Generator."""

from __future__ import annotations

import unittest

from quantum_rng import (
    build_coin_flip_circuit,
    build_multi_bit_circuit,
    quantum_dice_roll,
    quantum_pick_item,
    quantum_random_int,
    run_sampler,
)


class TestQuantumRNG(unittest.TestCase):
    def test_coin_flip_circuit_structure(self) -> None:
        qc = build_coin_flip_circuit()
        self.assertEqual(qc.num_qubits, 1)
        self.assertEqual(qc.num_clbits, 1)
        op_names = [inst.operation.name for inst in qc.data]
        self.assertEqual(op_names, ["h", "measure"])

    def test_coin_flip_balance(self) -> None:
        qc = build_coin_flip_circuit()
        counts, bitstrings = run_sampler(qc, shots=2048, seed=123)
        self.assertEqual(len(bitstrings), 2048)
        self.assertEqual(sum(counts.values()), 2048)
        ratio_zero = counts.get("0", 0) / 2048
        self.assertGreater(ratio_zero, 0.45)
        self.assertLess(ratio_zero, 0.55)

    def test_multi_bit_uniformity_and_range(self) -> None:
        qc = build_multi_bit_circuit(3)
        counts, _ = run_sampler(qc, shots=1024, seed=123)
        self.assertEqual(len(counts), 8)
        bits, value = quantum_random_int(4, seed=123)
        self.assertEqual(len(bits), 4)
        self.assertTrue(0 <= value <= 15)

    def test_dice_roll_and_item_picker(self) -> None:
        _, raw_val, _ = quantum_dice_roll(fair_six=False, seed=123)
        self.assertTrue(0 <= raw_val <= 7)

        _, fair_val, attempts = quantum_dice_roll(fair_six=True)
        self.assertTrue(1 <= fair_val <= 6)
        self.assertGreaterEqual(attempts, 1)

        items = [f"item-{i}" for i in range(16)]
        bits, idx, picked = quantum_pick_item(items, seed=123)
        self.assertEqual(len(bits), 4)
        self.assertEqual(picked, items[idx])

    def test_dice_roll_fair_six_seeds_no_hang(self) -> None:
        for seed in range(40):
            _, fair_val, attempts = quantum_dice_roll(fair_six=True, seed=seed)
            self.assertTrue(1 <= fair_val <= 6)
            self.assertGreaterEqual(attempts, 1)


if __name__ == "__main__":
    unittest.main()
