# Classical NOT & Quantum NOT Gate (Pauli-X)

## My Quantum ML Engineer Journey

Understanding classical and quantum logic through
mathematics, Python, Qiskit and visual representations.

---

## 1. Classical NOT Gate

The classical NOT gate reverses a binary input.

### Mathematical Formula

$$
y = 1-x
$$

### Visual Representation

```mermaid
flowchart LR
    A["Input: 0"] --> B["NOT"] --> C["Output: 1"]
    D["Input: 1"] --> E["NOT"] --> F["Output: 0"]

    style A fill:#2563eb,color:#fff
    style D fill:#2563eb,color:#fff
    style B fill:#7c3aed,color:#fff
    style E fill:#7c3aed,color:#fff
    style C fill:#15803d,color:#fff
    style F fill:#15803d,color:#fff
```

### Truth Table

| Input | Operation | Output |
|-------|-----------|--------|
| 0 | 1 - 0 | 1 |
| 1 | 1 - 1 | 0 |

### Python Implementation

[View Python Program](classical_not.py)

### Verified Results

| Input | Expected | Actual | Status |
|-------|----------|--------|--------|
| 0 | 1 | 1 | Passed |
| 1 | 0 | 0 | Passed |

---

## 2. Quantum NOT Gate (Pauli-X)

The Quantum NOT gate exchanges the computational
basis states of a qubit.

### Matrix Representation

$$
X = \begin{bmatrix}
0 & 1\\
1 & 0
\end{bmatrix}
$$

### Visual Representation

```mermaid
flowchart LR
    A["Ket 0: [1,0]"] --> B["X Gate"]
    B --> C["Ket 1: [0,1]"]

    D["Ket 1: [0,1]"] --> E["X Gate"]
    E --> F["Ket 0: [1,0]"]

    style A fill:#2563eb,color:#fff
    style D fill:#2563eb,color:#fff
    style B fill:#7c3aed,color:#fff
    style E fill:#7c3aed,color:#fff
    style C fill:#15803d,color:#fff
    style F fill:#15803d,color:#fff
```

### Mathematical Transformation

$$
X|0\rangle =
\begin{bmatrix}0\\1\end{bmatrix}
= |1\rangle
$$

$$
X|1\rangle =
\begin{bmatrix}1\\0\end{bmatrix}
= |0\rangle
$$

### Quantum Truth Table

| Input | Output | P(0) | P(1) |
|-------|--------|------|------|
| Ket 0 | Ket 1 | 0% | 100% |
| Ket 1 | Ket 0 | 100% | 0% |

### Qiskit Implementation

[View Qiskit Program](quantum_not.py)

---

## 3. Qiskit Practical Verification

### Test Case 1: Ket 0 to Ket 1

```mermaid
flowchart LR
    A["Ket 0"] --> B["X Gate"]
    B --> C["Ket 1"]
```

Verified output:

```text
Statevector([0.+0.j, 1.+0.j],
            dims=(2,))
```

### Test Case 2: Ket 1 to Ket 0

```mermaid
flowchart LR
    A["Ket 0"] --> B["X: Prepare Input"]
    B --> C["Ket 1"]
    C --> D["X: Apply NOT"]
    D --> E["Ket 0"]
```

Verified output:

```text
Statevector([1.+0.j, 0.+0.j],
            dims=(2,))
```

The current Qiskit program contains both X gates
and demonstrates the second test case.

The first test case was verified separately
using a single X gate.

---

## 4. Understanding the Statevector

```mermaid
flowchart TD
    A["Statevector: [1,0]"]
    A --> B["Index 0: Amplitude 1"]
    A --> C["Index 1: Amplitude 0"]
    B --> D["Probability = 100%"]
    C --> E["Probability = 0%"]

    style D fill:#15803d,color:#fff
```

| Index | Amplitude | Measurement Probability |
|-------|-----------|-------------------------|
| 0 | 1 + 0j | 100% |
| 1 | 0 + 0j | 0% |

- Index represents the measurement outcome.
- Amplitude determines the measurement probability.
- The squared magnitude of an amplitude gives
  its corresponding probability.
- The imaginary unit is represented by j in Python.
- dims=(2,) represents a two-dimensional quantum
  system.

---

## 5. Classical Machine Learning Connection

Binary label inversion is a simple example
of transforming classification labels.

```mermaid
flowchart LR
    A["Label 0"] --> B["1 - Label"]
    B --> C["Label 1"]

    D["Label 1"] --> E["1 - Label"]
    E --> F["Label 0"]
```

---

## 6. Quantum Machine Learning Connection

The X gate can encode classical binary data
into computational basis states.

```mermaid
flowchart LR
    A["Classical 0"] --> B["Initial Ket 0"]
    B --> C["No Gate"]
    C --> D["Encoded Ket 0"]

    E["Classical 1"] --> F["Initial Ket 0"]
    F --> G["X Gate"]
    G --> H["Encoded Ket 1"]

    style A fill:#b45309,color:#fff
    style E fill:#b45309,color:#fff
    style G fill:#7c3aed,color:#fff
    style D fill:#15803d,color:#fff
    style H fill:#15803d,color:#fff
```

---

## 7. Development Environment

| Technology | Details |
|------------|---------|
| Language | Python |
| Quantum SDK | Qiskit 2.6.2 |
| IDE | PyCharm |
| Version Control | Git |
| Repository | GitHub |

## 8. Implementation Results

- Classical NOT: 2/2 test cases passed.
- Quantum NOT: 2/2 test cases passed.
- Total practical verification: 4/4 passed.

## 9. Key Takeaway

Classical NOT flips a binary bit.

Quantum NOT exchanges the computational basis
states of a qubit.

The resulting quantum amplitudes determine
the measurement probabilities.

---

Building my Quantum ML Engineer journey in public —
from mathematical fundamentals to quantum intelligence.

**#QuantumDJ**

This repository is an independent educational
learning project.