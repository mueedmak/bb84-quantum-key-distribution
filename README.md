# BB84 Quantum Key Distribution Simulator

BB84 lets two people agree on a secret key and notice if someone listened in. This Python program simulates it one qubit at a time, uses the key to encrypt a message, and measures how often the listener is caught.

Made for the Information Security course at FAST-NUCES Islamabad.

![How often Eve is noticed](docs/eve_detection.png)

## The idea

1. Alice sends random bits, each encoded in one of two bases picked at random.
2. Bob measures each one in a random basis. They compare bases in public and keep the matches, about half.
3. Eve has to guess the basis too. When she guesses wrong, she disturbs the qubit, and a quarter of the kept bits end up wrong.
4. Alice and Bob compare a fifth of the kept bits. Any error means the key is thrown away.

Each compared bit has a 25% chance of showing Eve, so checking *n* bits catches her with probability 1 − 0.75ⁿ. In 1,000 simulated exchanges with 6 bits checked, she was noticed 81.6% of the time. The formula gives 82.2%.

## Run it

You need Python 3.10 or newer.

```bash
git clone https://github.com/mueedmak/bb84-quantum-key-distribution.git
cd bb84-quantum-key-distribution
pip install -r requirements.txt
python bb84.py -m "hello Bob" --seed 1
```

```text
Message:          hello Bob  (72 bits)
Qubits sent:      175
Public check:     0 of 14 bits wrong
Result:           no errors found, so the key is used
Alice's key:      0x9c24b99712c5fda54a
Encrypted:        0xf441d5fb7de5bfca28
Bob decrypts:     hello Bob
```

Now let Eve listen:

```bash
python bb84.py -m "hello Bob" --eavesdrop --seed 1
```

```text
Message:          hello Bob  (72 bits)
Qubits sent:      142
Public check:     6 of 14 bits wrong
Result:           someone is listening. The key is thrown away and nothing is sent.
```

`python bb84.py --trials 1000` repeats the exchange and draws the chart above. To run the tests, `pip install pytest`, then `pytest`.

## Limits

- The qubits are simulated with NumPy. No quantum hardware is involved.
- The channel has no noise, so every error points to Eve. Real systems accept some errors, then correct them and shorten the key.
- The public messages are assumed to be genuine. Real BB84 has to authenticate them.

## Team

| Name | Work |
|---|---|
| Abdul Mueed Malik | Topic research, encryption and decryption |
| Abdullah Nadeem | BB84 protocol |
| Muhammad Musaab | Simulation and eavesdropping |

In January 2027 I tidied the code, added the tests and the chart, and made the program stop when it finds Eve. The [presentation](Project%20Presentation.pptx) is the original.
