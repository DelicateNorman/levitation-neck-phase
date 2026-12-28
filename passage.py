"""Illustrate the first passage in the radial system. Floating point, not a proof."""

import numpy as np
from scipy.integrate import solve_ivp


def run(b, tol, annulus):
    a = 2.0
    start = 1e-6

    def solve(fun, start, end, state, target=None):
        if target is not None:
            target.terminal = True
            target.direction = -1
        sol = solve_ivp(
            fun,
            (start, end),
            state,
            method="DOP853",
            rtol=tol,
            atol=tol * 1e-5,
            events=target,
        )
        if not sol.success or (target and sol.status != 1):
            raise ArithmeticError(sol.message)
        return sol.t[-1], sol.y[:, -1]

    def motion(r, x):
        h, v, W, F = x
        return v, W - r * r / 2 - v / r, F / r / h**3, 2 * r / h

    init = [
        a + b * start**2 / 4,
        b * start / 2,
        b + start**2 / (2 * a**4),
        start**2 / a,
    ]
    if annulus:
        start = 1.0
        init = [2.0, 1.0, b, 3.0]
    R, (_, v, W, f) = solve(
        motion, start, 2 * np.sqrt(8 * b), init, lambda r, u: u[0] - 1
    )
    S = -v
    H = f / R / S**3
    w = H / S

    def local(y, r, V, P, F):
        return np.array(
            [
                w,
                P - H * r * r / (2 * S**2) - w * V / r,
                F / f * R / r / y**3,
                2 * r / S / y,
            ]
        )

    def log_branch(t, x):
        return local(np.exp(t), *x) * np.exp(t) / x[1]

    t0 = np.log(1 / H)
    t8 = np.log(8.0)

    def short(t, x):
        dr, dv, dp, df = local(*x)
        return x[2], dr, dv, dp, df

    _, inbound = solve(log_branch, t0, t8, [R, -1, W * H / S**2, f])
    _, out = solve(short, 0, 50, [8, *inbound], lambda t, x: 8 - x[0])
    _, end = solve(log_branch, t8, t0, out[1:])
    r, V, P, F = end
    est = np.sqrt(8 * P * S**2 / H)
    print(
        "annulus" if annulus else "axis",
        b,
        "incoming F",
        f,
        "tol",
        tol,
        "entry radius %.8g slope ratio %.8g" % (R, S * 16 / R**3),
        "gain %.9g rescaled curvature %.11g next scale %.9g" % (F - f, P, est),
    )
    return R, S, F, P, est


if __name__ == "__main__":
    for ann in (False, True):
        for b in [8.0, 32.0, 128.0, 512.0]:
            x = np.array(run(b, 1e-10, ann))
            y = np.array(run(b, 1e-12, ann))
            print("relative change", max(abs(x / y - 1)))
