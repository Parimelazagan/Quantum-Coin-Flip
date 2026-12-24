# Quantum Coin Flip & Random Bit Generator

A Python & Qiskit implementation of **Project 2** from the Quantum Computing Internship Handbook. This project demonstrates how quantum superposition and measurement collapse generate random bits, how multi-qubit registers produce uniform multi-bit numbers, and how those bits power practical mini-applications like a fair quantum die and a random item picker. Note that running on Qiskit's local `StatevectorSampler` simulator produces pseudo-random results using a classical RNG under the hood; true quantum randomness requires executing the circuit on real quantum hardware.

---

## Why Quantum Randomness?

Classical random number generators (PRNGs) like Python's `random` module use deterministic math formulas seeded with an initial value. If someone knows the seed and algorithm state, every future output becomes predictable.

In contrast, applying a **Hadamard gate ($H$)** to a qubit initialized in $|0\rangle$ places it into an equal superposition:

$$H|0\rangle = \frac{|0\rangle + |1\rangle}{\sqrt{2}}$$

When measured in the computational Z-basis, the state collapses probabilistically to `0` or `1` with a 50% / 50% chance—yielding random outcomes that do not exist prior to measurement.

---

## Project Structure

```text
project-2-quantum-coin-flip/
├── quantum_rng.py                  # Core Qiskit circuits, StatevectorSampler runner, and RNG helpers
├── main.py                         # Walkthrough script (Steps 1–3, mini-projects, and chart export)
├── test_quantum_rng.py             # Unit tests for circuit structure, balance, and utilities
├── coin_flip_and_multibit_charts.png  # Generated visualization of 1-qubit and 3-qubit counts
├── .gitignore                      # Excludes .venv/ and Python cache files
└── README.md
```

---

## What It Implements

1. **1-Qubit Quantum Coin Flip (`build_coin_flip_circuit`)**
   - Initializes a `QuantumCircuit(1, 1)`, applies `qc.h(0)`, and measures qubit `0` into classical bit `0`.
   - Prints the ASCII circuit diagram.

2. **50/50 Statistical Balance Check (`run_sampler`)**
   - Executes the circuit using Qiskit v2's `StatevectorSampler` across increasing shot counts (`64`, `512`, `4096`) to show how larger sample sizes smooth out random fluctuations around 50%.

3. **Multi-Bit Random Number Generator (`build_multi_bit_circuit`, `quantum_random_int`)**
   - Scales the circuit to `n` parallel qubits (`H` on every qubit + Z-basis measurement), producing `2^n` equally likely bitstrings in a single shot.
   - Verifies uniform distribution across all 8 outcomes (`000`–`111`) for a 3-qubit register over `2048` shots.

4. **Mini-Projects**
   - **Quantum Dice Roll (`quantum_dice_roll`)**: Uses 3 qubits to generate values in `0–7`, with optional rejection sampling to produce a fair `1–6` die roll (discarding `0` and `7` to avoid modulo bias).
   - **Random Item Picker (`quantum_pick_item`)**: Uses 4 qubits (`16` possible bitstrings) to uniformly select one item from a 16-item list of quantum computing concepts.

5. **Visualization**
   - Generates `coin_flip_and_multibit_charts.png` with side-by-side bar charts for the 1-qubit coin flip (`4096` shots) and 3-qubit uniform distribution (`2048` shots).

---

## Setup & Usage

### Prerequisites
- Python 3.10+ (tested on Python 3.14)
- `qiskit` (`>= 2.0`)
- `matplotlib`

### Installation
Using `uv` (or standard `pip`):

```powershell
uv venv
.venv\Scripts\activate
uv pip install qiskit matplotlib
```

### Run the Walkthrough & Generate Charts
```powershell
.venv\Scripts\python.exe main.py
```

### Run Unit Tests
```powershell
.venv\Scripts\python.exe -m unittest test_quantum_rng.py -v
```

---

## Sample Output

```text
[Step 1] 1-Qubit Quantum Coin-Flip Circuit:
     ┌───┐┌─┐
  q: ┤ H ├┤M├
     └───┘└╥┘
c: 1/══════╩═
           0

[Step 2] Simulating 50/50 Balance Across Shot Counts:
  shots=  64 -> '0':   31 (48.44%), '1':   33 (51.56%)
  shots= 512 -> '0':  253 (49.41%), '1':  259 (50.59%)
  shots=4096 -> '0': 2074 (50.63%), '1': 2022 (49.37%)
```

> **Note:** `StatevectorSampler` simulates exact quantum probabilities on your local CPU using classical sampling under the hood. Running the exact same `QuantumCircuit` on a real quantum processor (QPU) harvests physical quantum entropy, where hardware noise and readout bias may also appear.
