"""Arb enclosure for the limiting neck curvature. See the note for all tail bounds."""

from flint import arb as R, ctx


def incoming(n):
    s = R(1) / 8
    a = [R(1)]
    b = [R(1)]
    for j in range(1, n + 1):
        a.append(-2 * b[-1] / (j * (j + 1)))
        b.append(-sum((2 * j - i) * a[i] * b[j - i] for i in range(1, j + 1)) / (2 * j))
    e = R(2) ** (-n)
    val = sum(x * s**j for j, x in enumerate(a)) + R(0, e)
    der = sum(j * x * s**j for j, x in enumerate(a)) + R(0, (n + 1) * e)
    return 1 / s, -val.sqrt(), -s * der / 2


def series(state, n):
    h, v, w = state
    y = [h, v, w / 2]
    z = []
    square = []
    for j in range(n - 2):
        z.append((1 if not j else -sum(y[k] * z[j - k] for k in range(1, j + 1))) / h)
        square.append(sum(z[k] * z[j - k] for k in range(j + 1)))
        y.append(
            sum(square[k] * z[j - k] for k in range(j + 1))
            / ((j + 1) * (j + 2) * (j + 3))
        )
    return y


def step(state, delta, n=22):
    h, v, w = state
    t = R(0, delta)
    H = h + R(0, (h / 2).upper())
    W = w + t / (H.lower() ** 3)
    V = v + t * W
    if not (H > 0 and H.contains_interior(h + t * V)):
        raise ArithmeticError("tube")
    c = series(state, n + 1)
    b = series((H, V, W), n + 2)

    def eval_poly(i):
        def term(a, j):
            if i == 0:
                return a[j]
            if i == 1:
                return a[j + 1] * (j + 1)
            return a[j + 2] * ((j + 1) * (j + 2))

        val = term(b, n)
        for j in range(n - 1, -1, -1):
            val = term(c, j) + delta * val
        return val

    return tuple(eval_poly(i) for i in range(3))


def run():
    ctx.prec = 240
    state = incoming(170)
    count = 0
    for k in range(11):
        dt = R(2) ** (k - 5)
        for _ in range(512 if k == 0 else 128):
            state = step(state, dt)
            count += 1
        h, v, w = state
        if not (h > 0 and v > 0 and w > 0):
            raise ArithmeticError("outgoing")
        limit = w.union(w + 1 / (2 * h * h * v))
        print(count, "K", limit.str(20), "chi", (limit / 24).str(20), flush=True)
    return limit


if __name__ == "__main__":
    K = run()
    if not R("1.20984779177770027") < K < R("1.20984779177770028"):
        raise ArithmeticError("curvature")
    if not R(".05041032465740417") < K / 24 < R(".05041032465740419"):
        raise ArithmeticError("flux normalization")
    if K.contains(R("1.2098477917777003")) or K.contains(R("0.051") * 24):
        raise ArithmeticError("bad enclosure")
    try:
        step(incoming(170), R(16))
    except ArithmeticError:
        print(
            "tight brackets verified; two wrong constants excluded and oversized step rejected"
        )
    else:
        raise ArithmeticError("bad step")
