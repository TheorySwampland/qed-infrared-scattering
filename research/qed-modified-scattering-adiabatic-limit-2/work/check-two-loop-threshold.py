"""Check the threshold-log arithmetic in two-loop-threshold.md.

Run with: uv run --with sympy <path-to-this-file>

The input fragments are HTW arXiv:1811.09308v3 equations (49), (116),
and (121). This checks coefficient algebra, not the Feynman integral
calculation or a multivariable adiabatic-limit theorem.
"""

import sympy as sp


def logarithmic_part(expression, logarithm):
    expression = sp.expand(expression)
    return sum(expression.coeff(logarithm, degree) * logarithm**degree
               for degree in (1, 2))


z, log_threshold, finite_field, regulator, x = sp.symbols("z L f delta x")
q = -z / 8 + 3 * z**2 / 64
log_nome = log_threshold - 3 * z / 8

bare_vector = (
    12 * (1 + sp.Rational(68, 3) * q) * log_nome**2
    - 4 * (1 + 86 * q) * log_nome
)
bare_scalar = (
    -24 * (1 + sp.Rational(40, 3) * q) * log_nome**2
    + 20 * (1 + sp.Rational(436, 15) * q) * log_nome
)

field_counterterm = -1 / regulator + finite_field
mass_counterterm = -3 / regulator - 4
photon_counterterm = -sp.Rational(4, 3) / regulator
threshold_function = sp.symbols("H")
master_j2 = (
    -2 * regulator * log_threshold
    + 2 * regulator**2 * threshold_function
)

counterterm_vector_j2 = (
    -(1 - regulator) / (1 - 2 * regulator)
    * (
        field_counterterm / (2 * regulator) * (1 - 1 / x**2)
        + 2 * mass_counterterm * (1 / x**2 + 1 / x - 1 / (regulator * x**2))
    )
    * master_j2
)
counterterm_scalar_j2 = (
    -(
        (4 - 2 * regulator) * (1 - x) * field_counterterm
        - (3 - 2 * regulator) * (1 - x) * photon_counterterm
        + (4 - 2 * regulator) * (3 - x - 4 * regulator) * mass_counterterm
    )
    / (2 * regulator * (1 - 2 * regulator) * x)
    * master_j2
)

counterterm_vector = sp.expand(
    sp.series(counterterm_vector_j2, regulator, 0, 1).removeO()
).coeff(regulator, 0)
counterterm_scalar = sp.expand(
    sp.series(counterterm_scalar_j2, regulator, 0, 1).removeO()
).coeff(regulator, 0)

# Analytic terms in Li2(1+z) do not contribute to the requested logarithms.
threshold_function_near_shell = log_threshold**2 - z * log_threshold
substitution = {x: 1 + z, threshold_function: threshold_function_near_shell}
vector = sp.series(
    bare_vector + counterterm_vector.subs(substitution), z, 0, 2
).removeO()
scalar = sp.series(
    bare_scalar + counterterm_scalar.subs(substitution), z, 0, 2
).removeO()
projected = sp.series((1 + z / 2) * vector + scalar, z, 0, 2).removeO()
projected_logs = logarithmic_part(projected, log_threshold)
expected = z * (-4 * log_threshold**2 - 2 * finite_field * log_threshold)
assert sp.simplify(projected_logs - expected) == 0
print("Two-loop projected nonanalytic coefficient:", sp.factor(projected_logs))

vector_one_loop = (
    -(1 / x**2 - 1) * log_threshold - 1 / x - 1 - finite_field
)
scalar_one_loop = 4 * (1 / x - 1) * log_threshold + 2 + finite_field
projected_one_loop = sp.expand(sp.series(
    (1 + z / 2) * vector_one_loop.subs(x, 1 + z)
    + scalar_one_loop.subs(x, 1 + z), z, 0, 2
).removeO())
assert sp.simplify(projected_one_loop - z * (-2 * log_threshold - finite_field / 2)) == 0
print("One-loop projected coefficient:", sp.factor(projected_one_loop))
