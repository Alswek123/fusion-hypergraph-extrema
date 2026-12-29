"""Build the translation schemes for q=8,16 and test every character.

Run: python -B realize.py
Requires Python 3.10+ and NumPy. No other inputs are needed.

The program labels all q^4 group elements, then transforms each actual
connection-set indicator separately over (Z/4)^(2m). It uses no contrast
or predicted spectrum to perform the transform. The normalized matrix for
each parameter is extracted from those results before comparison with Q.
"""

from itertools import product

import numpy as np


def check(test, context):
    if not test:
        raise AssertionError(context)


def independent(values):
    """Return a basis of the binary span in ascending input order."""
    pivots = {}
    basis = []
    for v in values:
        x = int(v)
        while x:
            bit = x.bit_length() - 1
            if bit not in pivots:
                pivots[bit] = x
                basis.append(int(v))
                break
            x ^= pivots[bit]
    return basis


def fourier(indicator):
    """Positive-exponent Z/4 transform with exact real and imaginary parts."""
    # Each component at each stage is bounded by the number of inputs,
    # at most 65536. All transforms are therefore exact in signed int32.
    re = indicator.astype(np.int32)
    im = np.zeros_like(re)
    stride = 1
    while stride < re.size:
        parts = []
        for v in (re, im):
            u = np.moveaxis(v.reshape(-1, 4, stride), 1, 0)
            parts.append((u[0]+u[2], u[0]-u[2], u[1]+u[3], u[1]-u[3]))
        (a, b, c, d), (e, f, g, h) = parts
        re = np.stack((a+c, b-h, a-c, b+h), axis=1).ravel()
        im = np.stack((e+g, f+d, e-g, f-d), axis=1).ravel()
        stride *= 4
    check(not np.any(im), "unexpected imaginary part")
    return re


def test(m, poly):
    q = 1 << m
    s = q // 2
    n = q*q
    size = n*n
    omega = s*s
    d = omega + 1
    field = range(q)

    def multiply(a, b):
        z = 0
        while b:
            if b & 1:
                z ^= a
            b >>= 1
            a <<= 1
            if a >= q:
                a ^= poly
        return z

    mul = np.array([[multiply(i, j) for j in field] for i in field], np.int32)
    sq = np.diag(mul)
    rt = np.argsort(sq)
    inv = np.argmax(mul == 1, axis=1)
    check(np.all(mul[np.arange(1, q), inv[1:]] == 1), "field inverses")

    tr = np.zeros(q, np.int32)
    v = np.arange(q)
    for _ in range(m):
        tr ^= v
        v = sq[v]
    check(set(tr) == {0, 1} and sum(tr) == s, "absolute trace")

    # Binary lift L in the polynomial basis, not a character-sum formula.
    lift = []
    for a in field:
        bits = [1 << j for j in range(m) if a & (1 << j)]
        lift.append((sum(tr[i] for i in bits) +
                     2*sum(tr[mul[i, j]] for i in bits for j in bits if i < j)) % 4)
    L = np.array(lift, np.int32)
    for a, b in product(field, repeat=2):
        check((L[a ^ b]-L[a]-L[b]-2*tr[mul[a, b]]) % 4 == 0, "polarization")

    # Additive coordinates for one scalar via repeated group addition.
    # The first digit is least significant in both group and frequency indices.
    digits = np.array([[(i >> (2*j)) & 3 for j in range(m)] for i in range(n)],
                      np.int32)
    scalars = []
    for ds in digits:
        y = x = 0
        for j, digit in enumerate(ds):
            for _ in range(digit):
                x ^= int(rt[mul[y, 1 << j]])
                y ^= 1 << j
        scalars.append((y, x))
    check(len(set(scalars)) == n, "additive coordinates")
    scalar_index = {point: i for i, point in enumerate(scalars)}
    low, high = np.array(scalars, np.int32).T
    plus = (digits[:, None, :] + digits[None, :, :]) % 4
    powers = 4**np.arange(m)
    added = plus @ powers
    check(np.array_equal(low[added], low[:, None] ^ low[None, :]), "low addition")
    check(np.array_equal(high[added], high[:, None] ^ high[None, :] ^
                         rt[mul[low[:, None], low[None, :]]]), "carry")

    # Determine the ordinary Z/4 Fourier index of each scalar character
    # from its values on the generators. Check every scalar value separately.
    def indices(sign):
        result = []
        for u, z in scalars:
            exponents = (sign*L[mul[low, u]] + 2*tr[mul[high, u] ^ mul[low, z]]) % 4
            key = exponents[powers]
            check(np.array_equal((digits @ key) % 4, exponents), "character indexing")
            result.append(int(key @ powers))
        return np.array(result)

    positive, negative = indices(1), indices(-1)
    # In (1), the first scalar of the input pairs with the second frequency
    # scalar with positive L. The second pairs with the first with negative L.
    freq = (positive[None, :]*n + negative[:, None]).ravel()
    check(np.array_equal(np.sort(freq), np.arange(size)), "character bijection")

    U = np.flatnonzero(tr == 0)
    basis = independent(U)
    check(len(basis) == m-1, "trace kernel")
    Uindex = np.full(q, -1, np.int32)
    Uindex[U] = np.arange(s)
    dual = sum(tr[mul[b]] << j for j, b in enumerate(basis))
    check(len(set(dual)) == s, "dual basis")

    # Enumerate group points, also used to index all frequencies.
    y1, x1 = np.repeat(low, n), np.repeat(high, n)
    y2, x2 = np.tile(low, n), np.tile(high, n)
    lo_bits = y1*q + y2
    neg = np.array([scalar_index[(y, x ^ y)] for y, x in scalars])
    inverse = (neg[:, None]*n + neg[None, :]).ravel()
    finite = y1 != 0
    slope = mul[y2, inv[y1]]
    scale = np.where(finite, y1, y2)
    level = mul[inv[scale], np.where(finite, x1, x2)]
    f = mul[inv[scale], np.where(finite, x2 ^ mul[slope, x1], x1)]

    # Q on V in the order (ascending field representative, dual bit mask).
    Q = []
    for a in U:
        primal = 0
        for j, b in enumerate(basis):
            primal ^= b if (int(Uindex[a]) >> j) & 1 else 0
        check(primal == a and L[a] % 2 == 0, "binary indexing on U")
        for h in range(s):
            Q.append((int(L[a]) // 2 + (int(Uindex[a]) & h).bit_count()) % 2)
    Q = np.array(Q, np.int32)
    V = np.arange(omega)
    signs = 1 - 2*Q[V[:, None] ^ V[None, :]]
    check(int(np.sum(Q == 0)) == (s*s+s)//2, "hyperbolic zero count")
    check(np.array_equal(signs @ signs.T, omega*np.eye(omega, dtype=np.int32)),
          "Hadamard identity")

    weights = np.full(d, 2, np.int32)
    weights[omega] = 1 + q*s
    expected_sizes = weights * (n-1)
    expected = np.zeros((d, d), np.int32)
    expected[:omega, :omega] = signs
    expected[omega, omega] = s
    print(f"q={q} s={s} order={size} d={d} polynomial={poly:#b} U_basis={basis}")
    example = None
    for parameter in np.flatnonzero(tr == 1):
        A = np.where(finite, mul[slope ^ parameter, rt[slope]], 0)
        D = np.where(finite, sq[slope] ^ slope ^ sq[parameter], 1)
        check(np.all(D != 0), "direction denominators")
        colour = mul[f ^ A, inv[D]]
        split = (scale != 0) & (tr[colour] == 0)
        src_shift = np.where(finite, rt[slope] ^ mul[colour, slope ^ 1], 0)
        dst_shift = np.where(finite, rt[slope] ^ mul[colour, slope], colour)

        def label(shift):
            ids = np.where(split, Uindex[colour]*s + dual[level ^ shift], omega)
            ids[0] = d  # identity or principal frequency
            check(np.array_equal(np.bincount(ids), np.append(expected_sizes, 1)),
                  "class sizes")
            return ids

        source, target = label(src_shift), label(dst_shift)
        check(np.array_equal(source, source[inverse]), "symmetric connections")
        labels, representatives = np.unique(target, return_index=True)
        check(np.array_equal(labels, np.arange(d+1)), "frequency labels")
        table = np.empty((d+1, d), np.int32)
        for col in range(d):
            support = source == col
            # Surjective projection modulo 2 also gives all high coordinates
            # by doubling, hence this individual Cayley graph is connected.
            rank = len(independent(np.unique(lo_bits[support])))
            check(rank == 2*m, ("generation", q, parameter, col))
            spectrum = fourier(support)[freq]
            table[:, col] = spectrum[representatives]
            check(np.array_equal(table[target, col], spectrum),
                  ("frequency classes", q, parameter, col))
            check(spectrum[0] == expected_sizes[col] and max(table[:-1, col]) < spectrum[0],
                  ("simple valency", q, parameter, col))

        check(len(np.unique(table, axis=0)) == d+1, "dimension of spectral algebra")
        shifted = (table[:-1] + weights) * s
        check(np.all(shifted % n == 0), "integrality after scaling")
        normalized = shifted // n
        check(np.array_equal(normalized, expected), ("normalized table", q, parameter))
        if example is None:
            example = normalized
        print(f"  R={parameter} distinct_rows={d+1} spectra={d*size} "
              f"connected={d}/{d} PASS")

    print(f"  valencies V={expected_sizes[0]} Omega={expected_sizes[omega]}")
    print(f"  nonprincipal eigenvalues V={sorted(set(map(int, table[:-1, :omega].flat)))} "
          f"Omega={sorted(set(map(int, table[:-1, omega])))}")
    print("  Measured normalized table: V block in units of 1/s. "
          "Omega row and column zero except diagonal 1.")
    for row in example[:omega, :omega]:
        print("  " + "".join("+" if x == 1 else "-" for x in row))
    return s*d*size


if __name__ == "__main__":
    count = test(3, 0b1011) + test(4, 0b10011)
    print(f"TOTAL character sums={count} REALIZE_PASS")
