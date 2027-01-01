import numpy as np
import pytest

import bb84


@pytest.fixture(autouse=True)
def seed():
    np.random.seed(84)


def test_without_eve_both_sides_get_the_same_key():
    for _ in range(20):
        alice, bob, errors, _, _ = bb84.exchange(64, eavesdrop=False)
        assert alice == bob and errors == 0 and len(alice) == 64


def test_about_half_the_qubits_are_kept():
    rounds = sum(bb84.exchange(100, False)[4] for _ in range(30))
    assert 0.46 < 30 * 120 / rounds < 0.54


def test_eve_causes_about_25_percent_errors():
    pairs = [pair for _ in range(40) for pair in zip(*bb84.exchange(100, True)[:2])]
    assert 0.22 < np.mean([a != b for a, b in pairs]) < 0.28


def test_detection_rate_matches_theory():
    found = np.mean([bb84.exchange(32, True)[2] > 0 for _ in range(600)])
    assert abs(found - bb84.chance_of_detection(6)) < 0.06


def test_one_time_pad_round_trip():
    bits = bb84.string_to_bits("héllo")
    key = bb84.exchange(len(bits), False)[0]
    secret = bb84.apply_one_time_pad(bits, key)
    assert secret != bits
    assert bb84.bits_to_string(bb84.apply_one_time_pad(secret, key)) == "héllo"
