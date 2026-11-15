# /// script
# dependencies = ["mpmath==1.3.0"]
# ///
"""Numerical checks supplement, and do not replace, the proof in review.md."""

import mpmath as mp

mp.mp.dps = 90

for a in map(mp.mpf, ['0.25', '0.5']):
    normalization = (a / mp.pi)**2 * mp.sqrt(mp.pi / a)**4
    assert abs(normalization - 1) < mp.mpf('1e-80')
for r in map(mp.mpf, ['0.3', '2']):
    shell_difference = mp.exp(-(2*r*r)/(4*mp.mpf('0.5'))) - mp.exp(-(2*r*r)/(4*mp.mpf('0.25')))
    assert abs(shell_difference - (mp.exp(-r*r) - mp.exp(-2*r*r))) < mp.mpf('1e-80')


def beta(t):
    if t <= 1:
        return mp.mpf(0)
    if t >= 2:
        return mp.mpf(1)
    a = mp.exp(-1 / (t - 1))
    b = mp.exp(-1 / (2 - t))
    return a / (a + b)


print('d | angular relative error | I(d) | u(d e1,0) | Gaussian bound')
for d in map(mp.mpf, ['0.5', '0.25', '0.125']):
    energy = mp.sqrt(1 + d * d)
    angular = 2 * mp.pi * d * mp.quad(lambda t: 1 / (energy - d * t), [-1, 1])
    exact = 4 * mp.pi * mp.asinh(d)
    error = abs(angular / exact - 1)
    # t = r*d avoids integrating across an unresolved remote step.
    integral = mp.quad(lambda t: (mp.exp(-2 * (t / d)**2) - mp.exp(-3 * (t / d)**2)) * beta(t) / d,
                       [1, mp.mpf('1.125'), mp.mpf('1.25'), mp.mpf('1.5'), 2, mp.inf])
    bound = d * mp.exp(-2 / d**2) / 4
    wave = -mp.asinh(d) * integral / (4 * mp.pi**2)
    assert error < mp.mpf('1e-80')
    assert 0 < integral < bound
    assert wave < 0
    transverse = 2 * mp.pi * d * mp.quad(lambda t: (1-t*t) / (energy-d*t), [-1, 1])
    assert transverse > 0
    print(' | '.join(mp.nstr(v, 15) for v in [d, error, integral, wave, bound]))
print('PASS: normalization, angular identity, nonzero image, tail bound, transverse sign.')
