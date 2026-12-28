"""Independent floating checks. No interval claims."""

import numpy as np
from scipy.integrate import solve_ivp


def integrate(fun, a, b, u, tol):
    r = solve_ivp(fun, (a, b), u, method="DOP853", rtol=tol, atol=tol * 1e-3)
    if not r.success:
        raise ArithmeticError(r.message)
    return r.y[:, -1]


def constant(tol, cut):
    # Inbound: log height, negative slope, curvature times height squared.
    def inv(logh, y):
        v, A = y
        return (A * np.exp(-logh) / v, 2 * A + 1 / v)

    v, A = integrate(inv, np.log(cut), np.log(4), [-1, 0.5], tol)

    def ode(t, y):
        h, v, w = y
        return v, w, h**-3

    h, v, w = integrate(ode, 0, 2048, [4, v, A / 16], tol)
    print(
        "cut", cut, "direct K", w, "chi", w / 24, "residual tail", 1 / (2 * h * h * v)
    )


if __name__ == "__main__":
    constant(2.0e-11, 1.0e12)
    constant(8.0e-14, 1.0e16)
