from __future__ import annotations

import numpy as np

from frugal_doom.formatting import fmt_num, fmt_p, fmt_sci, fmt_signed
from frugal_doom.stats import gini_coefficient, lorenz_curve, top_share


def test_fmt_num_uses_indonesian_separators() -> None:
    assert fmt_num(1170.16, 2) == "1.170,16"
    assert fmt_num(55.24, 2) == "55,24"
    assert fmt_num(0.9869, 4) == "0,9869"


def test_fmt_p_and_scientific() -> None:
    assert fmt_p(0.2837) == "0,2837"
    assert fmt_p(0.0001) == "<0,001"
    assert fmt_sci(4.7733e-10) == "4,77 × 10⁻¹⁰"


def test_fmt_signed() -> None:
    assert fmt_signed(0.0230, 4) == "+0,0230"
    assert fmt_signed(-0.8600, 4) == "-0,8600"


def test_gini_perfect_equality() -> None:
    assert abs(gini_coefficient([1, 1, 1, 1])) < 1e-12


def test_gini_extreme_concentration() -> None:
    values = [0] * 99 + [100]
    assert gini_coefficient(values) > 0.98


def test_top_share() -> None:
    values = np.array([0] * 80 + [1] * 20)
    assert top_share(values, 0.20) == 100.0


def test_lorenz_curve_endpoints() -> None:
    population, cumulative = lorenz_curve([0, 0, 1, 3])
    assert population[0] == 0.0
    assert population[-1] == 1.0
    assert cumulative[0] == 0.0
    assert cumulative[-1] == 1.0
