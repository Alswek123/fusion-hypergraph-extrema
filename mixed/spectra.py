"""Exhaustive integer character checks for the GR(4,m)^2 colour contrasts.

Run with Python 3.10+ and NumPy: python -B spectra.py
No data files or other project modules are used.

The input arrays are indexed by the 2m base-four digits in a lifted field
basis. The transform uses positive powers of i and separate integer real
and imaginary parts. At every stage the absolute value of each component
is bounded by q^4 <= 65536, so signed 32-bit arithmetic is sufficient.
"""

import numpy as np


def require(test, context):
    if not test:
        raise AssertionError(context)


def transform(values, frequency_index):
    """Sum the input times i^Tr(det(Q,P)) for every Q in the group."""
    real = values.astype(np.int32)
    imag = np.zeros_like(real)
    stride = 1
    while stride < real.size:
        # Transform just one Z/4 digit, keeping all other digits fixed.
        a, b, c, d = np.moveaxis(real.reshape(-1, 4, stride), 1, 0)
        e, f, g, h = np.moveaxis(imag.reshape(-1, 4, stride), 1, 0)
        real = np.stack(
            (a+b+c+d, a-f-c+h, a-b+c-d, a+f-c-h), axis=1
        ).ravel()
        imag = np.stack(
            (e+f+g+h, e+b-g-d, e-f+g-h, e-b-g+d), axis=1
        ).ravel()
        stride *= 4
    require(not np.any(imag), "non-real transform of a symmetric array")
    return real[frequency_index]


def check_field(m, polynomial):
    q = 1 << m
    field = range(q)
    order = q**4

    def mul(a, b):
        product = 0
        while a:
            if a & 1:
                product ^= b
            a >>= 1
            b <<= 1
            if b >= q:
                b ^= polynomial
        return product

    square = [mul(a, a) for a in field]
    root = [square.index(a) for a in field]
    inverse = [None] + [
        next(b for b in field if mul(a, b) == 1) for a in range(1, q)
    ]

    # Ring element (a,b) denotes [a]+2[b] in Teichmueller coordinates.
    def add(u, v):
        a, b = u
        c, d = v
        return a ^ c, b ^ d ^ root[mul(a, c)]

    def ring_trace(pair):
        a, b = pair
        total = (0, 0)
        for _ in range(m):
            total = add(total, (a, b))
            a, b = square[a], square[b]
        lo, hi = total
        require(lo < 2 and hi < 2, ("ring trace", pair, total))
        return lo + 2 * hi

    def field_trace(a):
        total = 0
        for _ in range(m):
            total ^= a
            a = square[a]
        require(total < 2, ("field trace", total))
        return total

    tr = [field_trace(a) for a in field]
    require(all(ring_trace((a, 0)) % 2 == tr[a] for a in field), "trace reduction")

    def from_digits(index):
        total = (0, 0)
        for j in range(m):
            for _ in range(index % 4):
                total = add(total, (1 << j, 0))
            index //= 4
        return total

    def dual_digits(pair):
        # Coefficients of Tr(pair * [basis_j]) in Z/4.
        a, b = pair
        return sum(
            4**j * ring_trace((mul(a, 1 << j), mul(b, 1 << j)))
            for j in range(m)
        )

    ring = [from_digits(index) for index in range(q*q)]
    dual = [dual_digits(pair) for pair in ring]
    require(len(set(ring)) == len(set(dual)) == q*q, "basis or dual basis")
    # det(Q,P) pairs P's first coordinate with -Q_2, the second with Q_1.
    neg_dual = [dual_digits((a, a ^ b)) for a, b in ring]
    freq = np.array(
        [q*q * minus_second + first for first in dual for minus_second in neg_dual],
        dtype=np.int32,
    )
    require(np.array_equal(np.sort(freq), np.arange(order)), "frequency bijection")

    labels = np.empty(order, np.int32)
    source = np.zeros(order, np.int32)
    target = np.zeros(order, np.int32)
    field_count = 0
    signed_count = 0
    for R in field:
        if not tr[R]:
            continue
        field_count += 1
        for first, (a, b) in enumerate(ring):
            for second, (c, d) in enumerate(ring):
                index = first * q*q + second
                if a == c == 0:
                    labels[index] = -1 if b or d else -2  # axis or identity
                    continue
                if a:
                    i = mul(c, inverse[a])
                    h = mul(b, inverse[a])
                    z = mul(d ^ mul(i, b), inverse[a])
                    A = mul(i ^ R, root[i])
                    D = square[i] ^ i ^ square[R]
                    # The base colour ell is specified by z=A+ell*D.
                    ell = mul(z ^ A, inverse[D])
                    source[index] = h ^ root[i] ^ mul(ell, i ^ 1)
                    target[index] = h ^ root[i] ^ mul(ell, i)
                else:
                    ell = mul(b, inverse[c])  # infinity
                    h = mul(d, inverse[c])
                    source[index] = h
                    target[index] = h ^ ell
                labels[index] = ell

        axis = transform(labels == -1, freq)
        require(np.array_equal(axis, (labels < 0) * (q*q) - 1), ("axis", q, R))
        for ell in field:
            support = labels == ell
            require(int(support.sum()) == q * (q*q - 1), ("size", q, R, ell))
            spectrum = transform(support, freq)
            expected = support * (q*q) - q
            expected[0] = q * (q*q - 1)
            require(np.array_equal(spectrum, expected), ("base", q, R, ell))
            for tau in range(1, q):
                if tr[tau]:
                    continue
                signs = np.array([(-1)**tr[mul(tau, i)] for i in field], np.int32)
                actual = transform(support * signs[source], freq)
                phase = (-1)**(ring_trace((tau, 0)) // 2)
                wanted = phase * (q*q) * (labels == (ell ^ tau)) * signs[target]
                if not np.array_equal(actual, wanted):
                    idx = int(np.flatnonzero(actual != wanted)[0])
                    raise AssertionError(("contrast", q, R, ell, tau, idx,
                                          int(actual[idx]), int(wanted[idx])))
                signed_count += 1

    require(field_count == q//2, ("trace-one parameters", q))
    require(signed_count == field_count * q * (q//2 - 1), ("coverage", q))
    print(f"q={q} R_count={field_count} contrasts={signed_count} "
          f"frequencies_each={order} signed_values={signed_count * order} PASS",
          flush=True)
    return signed_count, signed_count * order


if __name__ == "__main__":
    # x^2+x+1, x^3+x+1, x^4+x+1
    totals = [check_field(m, poly) for m, poly in
              ((2, 0b111), (3, 0b1011), (4, 0b10011))]
    print(f"TOTAL contrasts={sum(s for s, _ in totals)} "
          f"signed_values={sum(v for _, v in totals)} SPECTRA_PASS")
