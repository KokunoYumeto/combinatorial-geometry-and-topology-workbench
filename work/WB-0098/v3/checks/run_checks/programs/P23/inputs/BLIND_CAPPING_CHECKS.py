#!/usr/bin/env python3
"""Numerical consistency checks for the independent capping reproof.

These are not a substitute for its all-parameter proofs. They compare the
projective ODE, its hypergeometric connection coefficient, gamma duplication,
an independent positive-integral formula, and the small-length expansion.
Negative controls deliberately use a wrong gamma branch and a wrong length
normalization.
"""
import json
import platform
import time

import mpmath as mp


def main():
    started = time.monotonic()
    mp.mp.dps = 85
    counts = {}
    worst = {}

    def check(name, residual, tolerance):
        counts[name] = counts.get(name, 0) + 1
        residual = abs(residual)
        worst[name] = max(worst.get(name, mp.mpf("0")), residual)
        assert residual < tolerance, (name, mp.nstr(residual, 25))

    def phi(x):
        return mp.im(mp.loggamma(1 + 1j*x) - mp.loggamma(mp.mpf(".5") + 1j*x))

    def log_radius(ell):
        x = ell/(4*mp.pi)
        return mp.log(4) + (phi(x) - mp.pi/4)/x

    lambdas = [mp.mpf(s) for s in [".02", ".1", ".5", "1", "3", "7", "20"]]
    samples = []
    for lam in lambdas:
        x, ell = lam/2, 2*mp.pi*lam
        a = (1 + 1j*lam)/2
        log_c = mp.loggamma(1 + 1j*lam) - 2*mp.loggamma(a)
        phase = -2*mp.im(log_c)
        ode_log_radius = -(mp.pi/2 + phase)/lam
        check("connection_vs_radius", ode_log_radius - log_radius(ell), mp.mpf("1e-75"))
        check("duplication_phase", phase + lam*mp.log(4) + 2*phi(x), mp.mpf("1e-75"))

        c = -mp.coth(mp.pi*lam/2)
        m0 = mp.matrix([[-mp.exp(-mp.pi*lam), 0], [0, -mp.exp(mp.pi*lam)]])
        m1 = mp.matrix([[-1+c, -c], [c, -1-c]])
        prod = m0*m1
        check("parabolic_matrix_determinant", mp.det(m1)-1, mp.mpf("1e-70"))
        check("second_parabolic_trace", prod[0, 0]+prod[1, 1]+2, mp.mpf("1e-45"))
        check("cusp_digamma_imaginary", mp.im(2*mp.digamma(1)-2*mp.digamma(a))
              + mp.pi*mp.tanh(mp.pi*lam/2), mp.mpf("1e-75"))

        def hyp(z):
            return mp.hyp2f1(a, a, 2*a, z)

        def sol(z):
            return z**a * (1-z)**mp.mpf(".5") * hyp(z)

        for z in [mp.mpf(s) for s in [".1", ".25", ".5", ".75", ".9"]]:
            q = ((1+lam**2)/z**2 + 1/(z-1)**2
                 - (1+lam**2)/(z*(z-1)))/4
            y = sol(z)
            check("hypergeometric_ode", (mp.diff(sol, z, 2) + q*y)/(1+abs(q*y)),
                  mp.mpf("1e-70"))
            f = hyp(z)
            arg_derivative = lam/z + 2*mp.im(mp.diff(hyp, z)/f)
            wronskian_derivative = lam/(z*(1-z)*abs(f)**2)
            assert arg_derivative > 0
            check("argument_derivative", (arg_derivative-wronskian_derivative)
                  /(1+wronskian_derivative), mp.mpf("1e-70"))

        z = 1-mp.mpf("1e-40")
        connection_lead = mp.exp(log_c)*(-mp.log(1-z)
                          + 2*mp.digamma(1)-2*mp.digamma(a))
        check("logarithmic_cusp_connection", hyp(z)/connection_lead-1,
              mp.mpf("1e-35"))

        digamma_derivative = mp.re(mp.digamma(1+1j*x)
                                  - mp.digamma(mp.mpf(".5")+1j*x))
        def positive_integrand(t):
            u = mp.exp(t/2)
            fsecond = u*(u-1)/(4*(u+1)**3)
            return fsecond*(1-mp.cos(x*t))/x**2
        positive_integral = mp.quad(positive_integrand,
                                   [0, 1, 2, 4, 8, 16, 32, 64, 128, 256])
        assert digamma_derivative > 0 and positive_integral > 0
        check("positive_integral", positive_integral-digamma_derivative,
              mp.mpf("1e-48"))
        logr = log_radius(ell)
        log_derivative = (x*digamma_derivative + mp.pi/4-phi(x))/(4*mp.pi*x*x)
        assert logr < mp.log(4) and log_derivative > 0
        samples.append({"ell": mp.nstr(ell, 16), "r": mp.nstr(mp.exp(logr), 16),
                        "dlogr_dell": mp.nstr(log_derivative, 16)})

    for ell in [mp.mpf(".02"), mp.mpf(".01"), mp.mpf(".005")]:
        expansion = (mp.log(16)-mp.pi**2/ell
                     - mp.zeta(3)*ell**2/(8*mp.pi**2)
                     + 3*mp.zeta(5)*ell**4/(128*mp.pi**4))
        check("small_length_remainder_divided_by_ell6",
              (log_radius(ell)-expansion)/ell**6, mp.mpf("1e-4"))

    # A principal argument of C loses the continuous monodromy branch.
    lam = mp.mpf(7)
    a = (1+1j*lam)/2
    cval = mp.gamma(1+1j*lam)/mp.gamma(a)**2
    wrong_branch_logr = -(mp.pi/2-2*mp.arg(cval))/lam
    branch_error = abs(wrong_branch_logr-log_radius(2*mp.pi*lam))
    assert branch_error > 1

    # Replacing x=ell/(4pi) by ell/(2pi) fails the independent ODE radius.
    ell = 2*mp.pi
    wrong_x = ell/(2*mp.pi)
    wrong_scale_logr = mp.log(4)+(phi(wrong_x)-mp.pi/4)/wrong_x
    scale_error = abs(wrong_scale_logr-log_radius(ell))
    assert scale_error > mp.mpf(".1")

    result = {
        "status": "PASS",
        "provenance": "GPT-6 Astra Pro; separate reasoning setting not exposed",
        "purpose": "Numerical consistency checks, not proofs or certified bounds",
        "python": platform.python_version(),
        "mpmath": mp.__version__,
        "decimal_precision": mp.mp.dps,
        "counts": counts,
        "worst_absolute_residuals": {k: mp.nstr(v, 12) for k, v in worst.items()},
        "negative_controls": {
            "principal_connection_argument_detected": True,
            "principal_argument_log_radius_error": mp.nstr(branch_error, 16),
            "wrong_length_normalization_detected": True,
            "wrong_normalization_log_radius_error": mp.nstr(scale_error, 16),
        },
        "samples": samples,
        "seconds": round(time.monotonic()-started, 3),
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
