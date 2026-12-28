"""Symbolic normalizations and the radial monotonicity identity."""

import sympy as s

r, h, v, W, F, d, R, k = s.symbols("r h v W F d R k", positive=True)
D = W - r * r / 2
u = [r, h, v, W, F]
flow = [1, v, D - v / r, F / (r * h**3), 2 * r / h]
energy = r * D * v + s.Rational(1, 2) * F * (1 / h**2 - 1) + r**2 * (h - 1)


def differentiate(f):
    return s.factor(sum(a * s.diff(f, x) for a, x in zip(flow, u)))


V = s.factor(differentiate(energy) / r - D**2)
print("dissipation remainder", V)
assert s.simplify(V - (h - 1) ** 2 * (2 * h * h + 2 * h + 1) / h**3) == 0
q = d**14 * F / (12 * d * r)
source = d**16 / 6
assert s.simplify(differentiate(d * r * q) / d / (d * r) - source / (d**4 * h)) == 0
assert s.simplify(q + (d**4 * h) ** 3 * differentiate(-(d**2) * W) / d / 12) == 0
S = R**3 / 16
H = F / R / S**3
ell = H / S
assert s.simplify(H**3 * H / ell**3 - F / R) == 0
ratio = s.factor(8 * k * S**2 / H / R**16)
print("source and pressure checks OK; squared ratio", ratio)
assert s.simplify(ratio - 8 * k / (16**5 * F)) == 0
