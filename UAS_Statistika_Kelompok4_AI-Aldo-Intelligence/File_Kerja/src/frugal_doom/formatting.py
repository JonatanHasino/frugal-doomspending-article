"""Number and p-value formatting helpers (Indonesian conventions).

The analysis stores raw numeric values.  Presentation layers (Markdown tables,
figures, and the DOCX manuscript) use these helpers so that decimal commas and
thousands separators are consistent everywhere.
"""

from __future__ import annotations

import math
from typing import Any

import pandas as pd

_SUPERSCRIPT = str.maketrans(
    {
        "0": "⁰",
        "1": "¹",
        "2": "²",
        "3": "³",
        "4": "⁴",
        "5": "⁵",
        "6": "⁶",
        "7": "⁷",
        "8": "⁸",
        "9": "⁹",
        "-": "⁻",
        "+": "⁺",
    }
)


def _is_missing(value: Any) -> bool:
    if value is None:
        return True
    try:
        return bool(pd.isna(value))
    except (TypeError, ValueError):
        return False


def fmt_num(value: Any, decimals: int = 2, thousands: bool = True) -> str:
    """Format a number with a decimal comma and optional thousands dots."""
    if _is_missing(value):
        return "—"
    if isinstance(value, str):
        return value
    number = float(value)
    if not math.isfinite(number):
        return "—"
    rendered = f"{number:,.{decimals}f}"
    if thousands:
        rendered = rendered.replace(",", "\u0000").replace(".", ",").replace("\u0000", ".")
    else:
        rendered = rendered.replace(".", ",")
    return rendered


def fmt_int(value: Any) -> str:
    """Format an integer with thousands dots."""
    if _is_missing(value):
        return "—"
    return f"{int(round(float(value))):,}".replace(",", ".")


def fmt_pct(value: Any, decimals: int = 2) -> str:
    """Format a proportion (0-1) as an Indonesian percentage."""
    if _is_missing(value):
        return "—"
    return f"{fmt_num(float(value) * 100, decimals, thousands=False)}%"


def fmt_p(value: Any, decimals: int = 4) -> str:
    """Format a p-value for a table (small values become '<0,001')."""
    if _is_missing(value):
        return "—"
    number = float(value)
    if number < 0.001:
        return "<0,001"
    return fmt_num(number, decimals, thousands=False)


def _sup(value: int) -> str:
    return str(value).translate(_SUPERSCRIPT)


def fmt_sci(value: Any, sig: int = 2) -> str:
    """Format a very small p-value as '4,77 × 10⁻¹⁰'."""
    if _is_missing(value):
        return "—"
    number = float(value)
    if number == 0:
        return "0"
    if not math.isfinite(number):
        return "—"
    exponent = int(math.floor(math.log10(abs(number))))
    mantissa = number / (10**exponent)
    return f"{fmt_num(mantissa, sig, thousands=False)} × 10{_sup(exponent)}"


def fmt_ci(lower: Any, upper: Any, decimals: int = 2) -> str:
    """Format a confidence interval with Indonesian separators."""
    return f"[{fmt_num(lower, decimals)}; {fmt_num(upper, decimals)}]"


def fmt_or_ci(or_value: Any, lower: Any, upper: Any, decimals: int = 2) -> str:
    """Format an odds/incidence-rate ratio with its 95% CI."""
    return f"{fmt_num(or_value, decimals)} [{fmt_num(lower, decimals)}; {fmt_num(upper, decimals)}]"


def fmt_signed(value: Any, decimals: int = 4) -> str:
    """Format a statistic with an explicit leading plus sign when positive."""
    if _is_missing(value):
        return "—"
    number = float(value)
    sign = "+" if number > 0 else ""
    return sign + fmt_num(number, decimals, thousands=False)
