# -- Imports --
from abc import ABCMeta, abstractmethod
from contextlib import contextmanager
import numpy as np
from typing import List
import argparse

# -- Quantum primitives --

KET_0 = np.array([[1], [0]], dtype=complex)
H = np.array([[1, 1], [1, -1]], dtype=complex) / np.sqrt(2)
X = np.array([[0, 1], [1, 0]], dtype=complex)

class Qubit(metaclass=ABCMeta):
    @abstractmethod
    def h(self): pass

    @abstractmethod
    def x(self): pass

    @abstractmethod
    def measure(self) -> bool: pass

    @abstractmethod
    def reset(self): pass

class QuantumDevice(metaclass=ABCMeta):
    @abstractmethod
    def allocate_qubit(self) -> Qubit:
        pass

    @abstractmethod
    def deallocate_qubit(self, qubit: Qubit):
        pass

    @contextmanager
    def using_qubit(self):
        qubit = self.allocate_qubit()
        try:
            yield qubit
        finally:
            qubit.reset()
            self.deallocate_qubit(qubit)

class SimulatedQubit(Qubit):
    def __init__(self):
        self.reset()

    def h(self):
        self.state = H @ self.state

    def x(self):
        self.state = X @ self.state

    def measure(self) -> bool:
        pr0 = np.abs(self.state[0, 0]) ** 2
        sample = np.random.random() < pr0
        return bool(0 if sample else 1)

    def reset(self):
        self.state = KET_0.copy()

class SingleQubitSimulator(QuantumDevice):
    def __init__(self):
        self.available_qubits = [SimulatedQubit()]

    def allocate_qubit(self) -> SimulatedQubit:
        if self.available_qubits:
            return self.available_qubits.pop()

    def deallocate_qubit(self, qubit: SimulatedQubit):
        self.available_qubits.append(qubit)

# -- Utility functions --

def prepare_classical_message(bit: bool, q: Qubit) -> None:
    if bit:
        q.x()

def sample_random_bit(device: QuantumDevice) -> bool:
    with device.using_qubit() as q:
        q.h()
        result = q.measure()
        q.reset()
    return result

def prepare_message_qubit(message: bool, basis: bool, q: Qubit) -> None:
    if message:
        q.x()
    if basis:
        q.h()

def measure_message_qubit(basis: bool, q: Qubit) -> bool:
    if basis:
        q.h()
    result = q.measure()
    q.reset()
    return result

def convert_to_hex(bits: List[bool]) -> str:
    return hex(int("".join(["1" if bit else "0" for bit in bits]), 2))

def apply_one_time_pad(message: List[bool], key: List[bool]) -> List[bool]:
    return [m ^ k for m, k in zip(message, key)]

def string_to_bits(message: str) -> List[bool]:
    return [bit == '1' for byte in message.encode('utf-8') for bit in format(byte, '08b')]

def bits_to_string(bits: List[bool]) -> str:
    bytes_data = []
    for i in range(0, len(bits), 8):
        byte = bits[i:i+8]
        if len(byte) == 8:
            byte_val = int(''.join('1' if b else '0' for b in byte), 2)
            bytes_data.append(byte_val)
    return bytes(bytes_data).decode('utf-8', errors='replace')

# -- BB84 transmission functions --

def send_single_bit_with_bb84(your_device: QuantumDevice, bob_device: QuantumDevice):
    your_message = sample_random_bit(your_device)
    your_basis = sample_random_bit(your_device)
    bob_basis = sample_random_bit(bob_device)

    with your_device.using_qubit() as q:
        prepare_message_qubit(your_message, your_basis, q)
        bob_measurement = measure_message_qubit(bob_basis, q)

    return (your_message, your_basis), (bob_measurement, bob_basis)

def send_single_bit_with_bb84_realistic(your_device: QuantumDevice, eve_device: QuantumDevice, bob_device: QuantumDevice):
    your_message = sample_random_bit(your_device)
    your_basis = sample_random_bit(your_device)

    eve_basis = sample_random_bit(eve_device)
    bob_basis = sample_random_bit(bob_device)

    with your_device.using_qubit() as q:
        prepare_message_qubit(your_message, your_basis, q)

        # Eve intercepts
        eve_measurement = measure_message_qubit(eve_basis, q)
        prepare_message_qubit(eve_measurement, eve_basis, q)  # Eve resends the qubit

        # Bob receives and measures
        bob_measurement = measure_message_qubit(bob_basis, q)

    return (your_message, your_basis), (bob_measurement, bob_basis)

# -- Simulation functions --

def exchange(n_bits: int, eavesdrop: bool):
    """
    Run BB84 until there are enough matching bases.

    Returns (alice_key, bob_key, errors, sample_size, rounds). A fifth of the kept
    bits is compared in public to look for Eve, and then thrown away.
    """
    your_device = SingleQubitSimulator()
    eve_device = SingleQubitSimulator()
    bob_device = SingleQubitSimulator()

    kept = []
    rounds = 0
    sample_size = max(1, n_bits // 5)

    while len(kept) < n_bits + sample_size:
        rounds += 1
        if eavesdrop:
            sent, received = send_single_bit_with_bb84_realistic(your_device, eve_device, bob_device)
        else:
            sent, received = send_single_bit_with_bb84(your_device, bob_device)
        if sent[1] == received[1]:
            kept.append((sent[0], received[0]))

    sample, kept = kept[:sample_size], kept[sample_size:]
    errors = sum(a != b for a, b in sample)
    return [a for a, _ in kept], [b for _, b in kept], errors, sample_size, rounds

def chance_of_detection(sample_size: int) -> float:
    """Eve picks the wrong basis half the time, and then Bob's bit is wrong half the time,
    so each compared bit shows her with probability 1/4"""
    return 1 - 0.75 ** sample_size

# -- Eavesdropping detection statistics --

def experiment_eavesdropping_detection(num_trials: int, n_bits: int, chart: str):
    """Repeat the exchange with Eve listening and save a chart of the errors found"""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    total_errors = [exchange(n_bits, eavesdrop=True)[2] for _ in range(num_trials)]
    sample_size = max(1, n_bits // 5)
    detected = sum(e > 0 for e in total_errors)
    expected = chance_of_detection(sample_size)
    print(f"{num_trials} exchanges, {n_bits}-bit keys, {sample_size} bits compared in each, Eve always listening")
    print(f"Eve was noticed in {detected} of {num_trials} ({detected / num_trials:.1%}). Theory: {expected:.1%}")

    xs = range(sample_size + 1)
    fig, ax = plt.subplots(figsize=(8, 4.2), dpi=130)
    ax.bar(xs, [total_errors.count(x) for x in xs], width=0.7,
           color=["#c2410c"] + ["#2563eb"] * sample_size)
    for x in xs:
        ax.text(x, total_errors.count(x), total_errors.count(x), ha="center", va="bottom")
    ax.set_xticks(list(xs), ["0\n(Eve missed)"] + [str(x) for x in xs if x])
    ax.set_title(f"Wrong bits in the {sample_size}-bit public check, {num_trials} exchanges with Eve listening",
                 loc="left", fontsize=11)
    ax.set_xlabel("Wrong bits found")
    ax.set_ylabel("Exchanges")
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(chart)
    print(f"Chart saved to {chart}")

# -- Main runner --

def main():
    parser = argparse.ArgumentParser(description="BB84 quantum key distribution simulator")
    parser.add_argument("-m", "--message", help="message to send (asked for if left out)")
    parser.add_argument("-e", "--eavesdrop", action="store_true", help="let Eve listen to the key exchange")
    parser.add_argument("-t", "--trials", type=int, metavar="N",
                        help="instead of sending a message, run N exchanges with Eve and save a chart")
    parser.add_argument("--chart", default="eve_detection.png", help="file name for the chart")
    parser.add_argument("--seed", type=int, help="make the run repeatable")
    args = parser.parse_args()

    if args.seed is not None:
        np.random.seed(args.seed)
    if args.trials is not None:
        if args.trials < 1:
            parser.error("--trials must be at least 1")
        experiment_eavesdropping_detection(args.trials, 32, args.chart)
        return

    message = args.message or input("Message to send: ")
    if not message:
        parser.error("the message is empty")
    message_bits = string_to_bits(message)

    alice_key, bob_key, errors, sample_size, rounds = exchange(len(message_bits), args.eavesdrop)
    print(f"Message:          {message}  ({len(message_bits)} bits)")
    print(f"Qubits sent:      {rounds}")
    print(f"Public check:     {errors} of {sample_size} bits wrong")
    if errors:
        print("Result:           someone is listening. The key is thrown away and nothing is sent.")
        return

    encrypted = apply_one_time_pad(message_bits, alice_key)
    print("Result:           no errors found, so the key is used")
    print(f"Alice's key:      {convert_to_hex(alice_key)}")
    print(f"Encrypted:        {convert_to_hex(encrypted)}")
    print(f"Bob decrypts:     {bits_to_string(apply_one_time_pad(encrypted, bob_key))}")
    if alice_key != bob_key:
        print("Eve was listening but the check missed her. Bob's key has errors, so his text is damaged.")

if __name__ == "__main__":
    main()
