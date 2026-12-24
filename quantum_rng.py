"""Quantum Coin Flip & Random Bit Generator (Project 2).

Uses Qiskit's QuantumCircuit and StatevectorSampler to generate random bits
from quantum superposition (Hadamard gate) and measurement collapse.
"""

from __future__ import annotations

from typing import Sequence, TypeVar

import numpy as np
from qiskit import QuantumCircuit
from qiskit.primitives import StatevectorSampler

T = TypeVar("T")


def build_coin_flip_circuit() -> QuantumCircuit:
    """Build a 1-qubit quantum coin-flip circuit (H gate + Z-basis measurement)."""
    qc = QuantumCircuit(1, 1, name="quantum_coin_flip")
    qc.h(0)
    qc.measure(0, 0)
    return qc


def build_multi_bit_circuit(num_bits: int) -> QuantumCircuit:
    """Build an n-qubit parallel random bit generator circuit."""
    if num_bits < 1:
        raise ValueError("num_bits must be at least 1")

    qc = QuantumCircuit(num_bits, num_bits, name=f"qrng_{num_bits}bit")
    qc.h(range(num_bits))
    qc.measure(range(num_bits), range(num_bits))
    return qc


def run_sampler(
    circuit: QuantumCircuit,
    shots: int = 1024,
    seed: int | None = None,
) -> tuple[dict[str, int], list[str]]:
    """Execute a circuit with StatevectorSampler and return counts and bitstrings."""
    sampler = StatevectorSampler(seed=seed)
    job = sampler.run([circuit], shots=shots)
    pub_result = job.result()[0]
    creg_name = circuit.cregs[0].name
    bit_array = getattr(pub_result.data, creg_name)
    counts = dict(bit_array.get_counts())
    bitstrings = list(bit_array.get_bitstrings())
    return counts, bitstrings


def quantum_random_int(num_bits: int, seed: int | None = None) -> tuple[str, int]:
    """Generate a single random n-bit string and its decimal integer value."""
    qc = build_multi_bit_circuit(num_bits)
    _, bitstrings = run_sampler(qc, shots=1, seed=seed)
    bits = bitstrings[0]
    return bits, int(bits, 2)


def quantum_dice_roll(
    fair_six: bool = True,
    seed: int | None = None,
) -> tuple[str, int, int]:
    """Roll a quantum die using 3 qubits (0-7), optionally rejecting 0 and 7 for 1-6.

    Returns:
        (bitstring, outcome, attempts)
    """
    qc = build_multi_bit_circuit(3)
    sampler = StatevectorSampler(seed=np.random.default_rng(seed))
    attempts = 0
    while True:
        attempts += 1
        pub_result = sampler.run([qc], shots=1).result()[0]
        bits = pub_result.data.c.get_bitstrings()[0]
        value = int(bits, 2)
        if not fair_six or 1 <= value <= 6:
            return bits, value, attempts


def quantum_pick_item(items: Sequence[T], seed: int | None = None) -> tuple[str, int, T]:
    """Pick a random item from a 16-item sequence using a 4-qubit superposition."""
    if len(items) != 16:
        raise ValueError("items must contain exactly 16 elements for the 4-qubit picker")

    bits, index = quantum_random_int(4, seed=seed)
    return bits, index, items[index]
