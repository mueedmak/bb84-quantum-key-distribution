# BB84 Quantum Key Distribution Simulator

A Python implementation of the **BB84 Quantum Key Distribution (QKD) protocol**, demonstrating secure quantum key exchange, eavesdropping detection, and secure communication principles. This project simulates how two parties establish a shared secret key while detecting interception attempts using the fundamental laws of quantum mechanics.

---

## Overview

Quantum Key Distribution (QKD) provides a fundamentally secure method for exchanging cryptographic keys. Unlike traditional public-key cryptography, BB84 relies on quantum mechanics to detect eavesdropping rather than computational hardness.

This project implements a complete simulation of the BB84 protocol, including quantum state preparation, basis selection, key generation, and interception detection.

---

## Features

- Complete BB84 Quantum Key Distribution simulation
- Random bit generation
- Random basis selection
- Quantum state encoding
- Receiver measurement simulation
- Shared secret key generation
- Basis reconciliation
- Eavesdropping detection simulation
- Quantum Bit Error Rate (QBER) calculation
- Secure key extraction
- Interactive demonstration

---

## Technologies Used

- Python 3
- Random module
- Quantum Cryptography concepts
- BB84 Protocol
- Information Security

---

## Project Workflow

1. Alice generates random bits.
2. Alice randomly selects quantum bases.
3. Bits are encoded into quantum states.
4. Quantum states are transmitted.
5. Bob randomly selects measurement bases.
6. Bob measures incoming qubits.
7. Alice and Bob publicly compare bases.
8. Matching bases are kept.
9. Shared secret key is generated.
10. Error rate is calculated.
11. Presence of an eavesdropper is detected if the error exceeds the threshold.

---

## BB84 Protocol

The implementation follows the standard BB84 protocol:

- Random bit generation
- Random basis selection
- Quantum state preparation
- Quantum transmission
- Measurement
- Basis reconciliation
- Key sifting
- Error estimation
- Secure key generation

---

## Security Features

- Quantum eavesdropping detection
- Secure key exchange
- Random basis selection
- Quantum Bit Error Rate (QBER) analysis
- Privacy-preserving communication
- No shared secret required before communication

---

## Applications

- Secure key exchange
- Quantum communication
- Government communications
- Financial systems
- Military communications
- Future quantum internet
- Research and education

---

## Project Structure

```
.
├── bb84.py
├── Project Presentation.pptx
└── README.md
```

---

## Requirements

- Python 3.x

No external libraries are required.

---

## Running the Project

Clone the repository:

```bash
git clone https://github.com/mueedmak/bb84-quantum-key-distribution.git
```

Navigate to the project directory:

```bash
cd bb84-quantum-key-distribution
```

Run the simulator:

```bash
python bb84.py
```

---

## Expected Output

The simulator demonstrates:

- Alice's generated bits
- Alice's selected bases
- Bob's measurement bases
- Measured bits
- Matching bases
- Shared secret key
- Quantum Bit Error Rate (QBER)
- Eavesdropping detection results

---

## Learning Outcomes

- Quantum Cryptography fundamentals
- Quantum Key Distribution (QKD)
- BB84 protocol implementation
- Quantum communication principles
- Secure key exchange
- Information security concepts
- Quantum eavesdropping detection

---

## Future Improvements

- Graphical user interface
- Multi-user quantum communication
- BBM92 protocol implementation
- E91 Quantum Key Distribution
- Quantum channel noise simulation
- Error correction
- Privacy amplification
- Qiskit integration for quantum simulation

---

## Author

**Abdul Mueed Malik**

BS Cyber Security

FAST – National University of Computer and Emerging Sciences

Islamabad Campus

---

## License

This project was developed for educational purposes as part of the **Information Security** course.
