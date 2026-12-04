"""Check the finite replay and predictive-message formulas with Python 3."""

from collections import Counter, defaultdict
from itertools import product
from math import isclose, sqrt
from random import Random


def expected_value(weights_by_message):
    return sum(sqrt(sum(weight**2 for weight in weights.values()))
               for weights in weights_by_message.values())


def message_weights(joint, encoding):
    """Aggregate P(Y=y, S=word) after replacing Y by its message."""
    weights = defaultdict(Counter)
    for (readout, word), probability in joint.items():
        weights[encoding[readout]][word] += probability
    return weights


def squared_prefix_masses(weights):
    masses = defaultdict(float)
    for word, weight in weights.items():
        for length in range(len(word) + 1):
            masses[word[:length]] += weight**2
    return masses


def empty_state():
    return [[0.0] * 4 for _ in range(4)]


def bell_state():
    state = empty_state()
    for row, column in product((0, 3), repeat=2):
        state[row][column] = 0.5
    return state


def amplitude_damping(state, transmissivity):
    """Apply both Kraus terms to the data qubit, with the reference first."""
    root = sqrt(transmissivity)
    no_jump = (1.0, root, 1.0, root)
    result = [[no_jump[row] * state[row][column] * no_jump[column]
               for column in range(4)] for row in range(4)]
    for row, column in product((0, 2), repeat=2):
        result[row][column] += (1.0 - transmissivity) * state[row + 1][column + 1]
    return result


def check_replay(joint, encoding):
    """Route each record and average the Bell outputs before taking concurrence."""
    weights_by_message = message_weights(joint, encoding)
    total_state = empty_state()
    for weights in weights_by_message.values():
        masses = squared_prefix_masses(weights)
        for word, probability in weights.items():
            if not probability:
                continue
            state = bell_state()
            for length in range(len(word)):
                parent = masses[word[:length]]
                child = masses[word[:length + 1]]
                state = amplitude_damping(state, child / parent)
            survivor_amplitude = probability / sqrt(masses[()])
            assert isclose(2 * state[0][3], survivor_amplitude, abs_tol=1e-12)
            assert isclose(2 * state[3][3], survivor_amplitude**2, abs_tol=1e-12)
            for row, column in product(range(4), repeat=2):
                total_state[row][column] += probability * state[row][column]

    assert isclose(sum(total_state[i][i] for i in range(4)), 1.0)
    for row, column in product(range(4), repeat=2):
        if row != column and (row, column) not in {(0, 3), (3, 0)}:
            assert total_state[row][column] == 0.0
    concurrence = max(0.0, 2 * (abs(total_state[0][3])
                                 - sqrt(total_state[1][1] * total_state[2][2])))
    assert isclose(concurrence, expected_value(weights_by_message), abs_tol=1e-12)
    return concurrence


def streaming_modulo(word, radix, alphabet_size):
    residue = 0
    for digit in word:
        residue = (radix * residue + digit) % alphabet_size
    return residue


def check_uniform_cases():
    exhaustive_cases = 0
    streaming_cases = 0
    for m, rounds, largest_k in [(2, 1, 4), (2, 2, 4), (2, 3, 4),
                                  (3, 2, 3), (3, 4, 12), (4, 3, 13)]:
        words = list(product(range(m), repeat=rounds))
        count = len(words)
        joint = {(word, word): 1 / count for word in words}
        for k in range(1, largest_k + 1):
            encoding = {word: streaming_modulo(word, m, k) for word in words}
            assert list(encoding.values()) == [label % k for label in range(count)]
            bin_sizes = Counter(encoding.values())
            quotient, remainder = divmod(count, k)
            assert [bin_sizes[a] for a in range(k)] == [
                quotient + (a < remainder) for a in range(k)]
            balanced = ((k - remainder) * sqrt(quotient)
                        + remainder * sqrt(quotient + 1)) / count
            assert isclose(check_replay(joint, encoding), balanced)
            streaming_cases += 1

            if count <= 9:
                best = max(sum(sqrt(size) for size in Counter(labels).values()) / count
                           for labels in product(range(k), repeat=count))
                assert isclose(best, balanced)
                exhaustive_cases += 1
    return streaming_cases, exhaustive_cases


def best_noisy_value(joint, readouts, k):
    best = 0.0
    for labels in product(range(k), repeat=len(readouts)):
        encoding = dict(zip(readouts, labels))
        best = max(best, check_replay(joint, encoding))
    return best


def check_noisy_readouts():
    words = list(product(range(2), repeat=2))
    # The second bit is read exactly; the first bit flips with probability 1/4.
    joint = {(readout, word): (3 if readout[0] == word[0] else 1) / 16
             for readout, word in product(words, repeat=2) if readout[1] == word[1]}
    values = [0.5, sqrt(2) / 2, (2 * sqrt(2) + sqrt(10)) / 8, sqrt(10) / 4]
    for k, value in enumerate(values, start=1):
        assert isclose(best_noisy_value(joint, words, k), value)
    use_noisy_bit = {readout: readout[0] for readout in words}
    assert isclose(check_replay(joint, use_noisy_bit), sqrt(5) / 4)

    # An independent readout gives the same value at every message budget.
    joint = {(readout, word): weight * 0.5
             for readout in (0, 1) for word, weight in zip(words, (0.5, 1 / 3, 1 / 6, 0))}
    for k in (1, 2, 3):
        assert isclose(best_noisy_value(joint, (0, 1), k), sqrt(14) / 6)
    return len(values) + 3


def check_weighted_cases():
    random = Random(20261204)
    for _ in range(100):
        m = random.randrange(2, 5)
        rounds = random.randrange(1, 5)
        words = list(product(range(m), repeat=rounds))
        readouts = range(random.randrange(2, 7))
        counts = {(readout, word): random.randrange(6)
                  for readout, word in product(readouts, words)}
        counts[0, words[0]] += 1
        total = sum(counts.values())
        joint = {pair: count / total for pair, count in counts.items()}
        k = random.randrange(1, len(readouts) + 2)
        encoding = {readout: random.randrange(k) for readout in readouts}
        check_replay(joint, encoding)


def main():
    streaming, exhaustive = check_uniform_cases()
    noisy = check_noisy_readouts()
    check_weighted_cases()
    print(f"Checked {streaming} streaming modulo encodings, {exhaustive} exhaustive "
          f"uniform optima, {noisy} noisy-readout optima and 100 weighted replay cases.")


if __name__ == "__main__":
    main()
