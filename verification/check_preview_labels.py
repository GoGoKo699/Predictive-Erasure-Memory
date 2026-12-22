"""Check the exact three-label memory on eight sites with two erasures.

The two fresh refills supply the next clean zeros. A permutation on the six
survivors outputs four logical wires and two unrestricted residual wires.
We keep the erased bits in an inaccessible environment to test coherence.

The graph check uses the entropy lemma that a single label cannot correct
three disjoint pairs. It verifies the combinatorial part of the converse.
"""

from collections import Counter
from itertools import combinations, product

if not __debug__:
    raise SystemExit("Assertions are required. Run without -O.")

SITES = tuple(range(8))
MASKS = tuple(combinations(SITES, 2))
RESERVE = {1: (0, 1), 2: (2, 3)}
LOGICAL = tuple(product(range(2), repeat=4))
RESIDUAL = tuple(product(range(2), repeat=2))


def label_for(mask):
    for label, pair in RESERVE.items():
        if set(mask).intersection(pair):
            return label
    return 3


def encode(label, x, g, a, b):
    """Basis permutation after a Hadamard on the first zero for labels 1, 2."""
    if label == 3:
        return x + g + (a, b)
    # With b = 0, the two values of a give complementary even-parity words.
    word = x + ((sum(x) % 2) ^ b, 0)
    active = iter(bit ^ a for bit in word)
    reserve = iter(g)
    return tuple(next(reserve) if i in RESERVE[label] else next(active)
                 for i in SITES)


def split(word, mask):
    kept = tuple(word[i] for i in SITES if i not in mask)
    lost = tuple(word[i] for i in mask)
    return kept, lost


def decoder(label, mask):
    """Construct a table indexed only by the six surviving bits."""
    strings = set(product(range(2), repeat=6))
    if label == 3:
        assert min(mask) >= 4
        return {s: s for s in strings}

    table = {}
    pair = RESERVE[label]
    if mask == pair:
        # The whole active block survived. Keep the two auxiliary outputs.
        for x, (a, b) in product(LOGICAL, RESIDUAL):
            kept, _ = split(encode(label, x, (0, 0), a, b), mask)
            table[kept] = x + (a, b)
    else:
        # Even parity determines the missing active bit, so the decoder
        # can output it alongside the surviving reserve bit.
        (missing,) = set(mask) - set(pair)
        (spare,) = set(pair) - set(mask)
        for x, g, a in product(LOGICAL, RESIDUAL, range(2)):
            word = encode(label, x, g, a, 0)
            kept, _ = split(word, mask)
            out = x + (word[missing], word[spare])
            assert table.setdefault(kept, out) == out
    assert set(table) == set(table.values()) == strings
    return table


def check_mask(mask, label):
    """Test the isometry I_logical tensor V_mask on all 64 input vectors."""
    table = decoder(label, mask)
    branches = range(1 if label == 3 else 2)
    vectors = {}
    for g, x in product(RESIDUAL, LOGICAL):
        # Every amplitude has the common factor 1/sqrt(len(branches)).
        # No other operation introduces a phase. Sum amplitudes before
        # taking inner products, retaining both lost bits coherently.
        vector = Counter()
        for a in branches:
            kept, lost = split(encode(label, x, g, a, 0), mask)
            out = table[kept]
            assert out[:4] == x
            vector[out[4:], lost] += 1
        assert vectors.setdefault(g, vector) == vector

    # The residual-to-(residual, environment) map is independent of x
    # and preserves inner products, including off-diagonal coherences.
    for g, h in product(RESIDUAL, repeat=2):
        overlap = sum(v * vectors[h][key] for key, v in vectors[g].items())
        assert overlap == len(branches) * (g == h)


def check_two_labels():
    """Count two-colorings of K8 that avoid monochromatic 3-edge matchings."""
    forbidden = [[] for _ in MASKS]
    for i, j, k in combinations(range(len(MASKS)), 3):
        if len(set(MASKS[i] + MASKS[j] + MASKS[k])) == 6:
            forbidden[k].append((1 << i) | (1 << j))
    assert sum(map(len, forbidden)) == 420

    def count(k, red, blue):
        if k == len(MASKS):
            return 1
        total = 0
        # A partial coloring can be pruned exactly when the new edge
        # completes a forbidden triple with two earlier edges of its color.
        if not any(red & pair == pair for pair in forbidden[k]):
            total += count(k + 1, red | (1 << k), blue)
        if not any(blue & pair == pair for pair in forbidden[k]):
            total += count(k + 1, red, blue | (1 << k))
        return total

    assert count(0, 0, 0) == 0


if __name__ == "__main__":
    for label in (1, 2, 3):
        outputs = {encode(label, x, g, a, b)
                   for x, g, (a, b) in product(LOGICAL, RESIDUAL, RESIDUAL)}
        assert len(outputs) == 256
    counts = Counter()
    for mask in MASKS:
        label = label_for(mask)
        check_mask(mask, label)
        counts[label] += 1
    assert counts == {1: 13, 2: 9, 3: 6}
    print("All 28 masks pass the coherent recovery check (13, 9, 6).")
    check_two_labels()
    print("No two-coloring avoids all 420 three-edge matchings.")
