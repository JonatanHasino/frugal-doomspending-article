"""Regression models and sensitivity analyses."""

from __future__ import annotations

import re
import warnings
from typing import Any

import numpy as np
import pandas as pd
import statsmodels.api as sm
from sklearn.metrics import brier_score_loss, roc_auc_score, roc_curve
from statsmodels.stats.outliers_influence import variance_inflation_factor

from .config import FEATURES, RANDOM_STATE
from .stats import hosmer_lemeshow


def make_high_engagement(
    df: pd.DataFrame,
    rule: str = "gt_q3",
    *,
    fraction: float | None = None,
    seed: int = RANDOM_STATE,
) -> tuple[pd.Series, float, str]:
    """Create the binary high-engagement outcome under a stated rule.

    ``gt_q3`` is the pre-specified primary rule (strictly above the third
    quartile).  Because engagement is heavily tied at 2, this yields 18.5% in
    the positive class rather than exactly 25%; the manuscript reports this
    explicitly.  Alternative thresholds are used only in sensitivity analyses.
    """
    engagement = df["total_engagement"].astype(float)
    q3 = float(engagement.quantile(0.75))

    if rule == "gt_q3":
        y = (engagement > q3).astype(int)
        threshold = q3
    elif rule == "ge_q3":
        y = (engagement >= q3).astype(int)
        threshold = q3
    elif rule == "ge_p90":
        threshold = float(engagement.quantile(0.90))
        y = (engagement >= threshold).astype(int)
    elif rule.startswith("top") or rule.startswith("random_top"):
        if fraction is None:
            match = re.search(r"top(\d+)", rule)
            if not match:
                raise ValueError(f"Cannot parse top-fraction rule: {rule}")
            fraction = float(match.group(1)) / 100.0
        y, threshold = _top_fraction_with_random_ties(engagement, fraction, seed)
    else:
        raise ValueError(f"Unknown high-engagement rule: {rule}")

    return y, threshold, rule


def _top_fraction_with_random_ties(
    engagement: pd.Series,
    fraction: float,
    seed: int,
) -> tuple[pd.Series, float]:
    """Select exactly ``fraction`` of posts, randomly breaking ties at the cut-off."""
    n = len(engagement)
    k = max(1, int(round(fraction * n)))
    values = engagement.to_numpy()
    sorted_desc = np.sort(values)[::-1]
    cutoff = float(sorted_desc[k - 1])

    y = pd.Series((values > cutoff).astype(int), index=engagement.index)
    tie_indices = np.flatnonzero(values == cutoff)
    needed = k - int(y.sum())
    if needed > 0:
        rng = np.random.default_rng(seed)
        chosen = rng.choice(tie_indices, size=needed, replace=False)
        y.iloc[chosen] = 1
    return y.astype(int), cutoff


def prepare_design_matrix(df: pd.DataFrame) -> pd.DataFrame:
    """Return the design matrix with a constant and the five predictors."""
    return sm.add_constant(df[FEATURES].astype(float), has_constant="add")


def _vif_values(x: pd.DataFrame) -> dict[str, float]:
    values = x.to_numpy(dtype=float)
    result: dict[str, float] = {}
    for position in range(1, values.shape[1]):
        name = x.columns[position]
        try:
            result[name] = float(variance_inflation_factor(values, position))
        except Exception:
            result[name] = float("nan")
    return result


def _coefficient_table(
    model,
    *,
    exponentiate: bool = False,
    vif: dict[str, float] | None = None,
) -> pd.DataFrame:
    params = model.params
    bse = model.bse
    pvalues = model.pvalues
    conf = model.conf_int()
    try:
        zvalues = model.tvalues
    except Exception:
        zvalues = params / bse

    rows = []
    for name in params.index:
        row = {
            "variable": name,
            "beta": float(params[name]),
            "se": float(bse[name]),
            "z": float(zvalues[name]),
            "p": float(pvalues[name]),
            "ci_lower": float(conf.loc[name, 0]),
            "ci_upper": float(conf.loc[name, 1]),
            "vif": float(vif.get(name, np.nan)) if vif else np.nan,
        }
        if exponentiate:
            row["ratio"] = float(np.exp(row["beta"]))
            row["ratio_ci_lower"] = float(np.exp(row["ci_lower"]))
            row["ratio_ci_upper"] = float(np.exp(row["ci_upper"]))
        rows.append(row)
    return pd.DataFrame(rows)


def fit_logistic(
    df: pd.DataFrame,
    *,
    rule: str = "gt_q3",
    seed: int = RANDOM_STATE,
) -> dict[str, Any]:
    """Fit the binary logistic regression and return tables and fit metrics."""
    x = prepare_design_matrix(df)
    y, threshold, rule_used = make_high_engagement(df, rule=rule, seed=seed)
    model = sm.Logit(y, x).fit(disp=False, maxiter=200)

    vif = _vif_values(x)
    table = _coefficient_table(model, exponentiate=True, vif=vif)
    probabilities = model.predict(x)
    hl = hosmer_lemeshow(y.to_numpy(), probabilities.to_numpy(), groups=10)

    n = len(y)
    llf = float(model.llf)
    llnull = float(model.llnull)
    cox_snell = float(1.0 - np.exp((2.0 / n) * (llnull - llf)))
    nagelkerke = float(cox_snell / (1.0 - np.exp((2.0 / n) * llnull)))
    auc = float(roc_auc_score(y, probabilities))
    brier = float(brier_score_loss(y, probabilities))

    margeff = model.get_margeff(at="overall")
    ame = (
        margeff.summary_frame()
        .reset_index()
        .rename(
            columns={
                "index": "variable",
                "dy/dx": "dy_dx",
                "Std. Err.": "se",
                "z": "z",
                "Pr(>|z|)": "p",
                "Conf. Int. Low": "ci_lower",
                "Cont. Int. Hi.": "ci_upper",
            }
        )
    )
    ame = ame[["variable", "dy_dx", "se", "z", "p", "ci_lower", "ci_upper"]]

    predictions = pd.DataFrame(
        {
            "y": y.to_numpy(),
            "probability": probabilities.to_numpy(),
            "predicted": (probabilities >= 0.5).astype(int).to_numpy(),
        }
    )

    metrics = {
        "n": int(n),
        "events": int(y.sum()),
        "event_rate": float(y.mean()),
        "threshold": float(threshold),
        "rule": rule_used,
        "llf": llf,
        "llnull": llnull,
        "llr": float(model.llr),
        "llr_pvalue": float(model.llr_pvalue),
        "df_model": int(model.df_model),
        "cox_snell": cox_snell,
        "nagelkerke": nagelkerke,
        "auc": auc,
        "brier": brier,
        "hosmer_lemeshow": {
            "statistic": hl["statistic"],
            "p_value": hl["p_value"],
            "dof": hl["dof"],
            "groups": hl["groups"],
        },
    }
    return {
        "model": model,
        "x": x,
        "y": y,
        "table": table,
        "ame": ame,
        "predictions": predictions,
        "metrics": metrics,
        "calibration": hl["calibration"],
    }


def fit_negative_binomial(
    df: pd.DataFrame,
    *,
    alpha: float = 1.0,
) -> dict[str, Any]:
    """Negative binomial GLM on the count outcome (robustness check)."""
    x = prepare_design_matrix(df)
    y = df["total_engagement"].astype(float)
    model = sm.GLM(y, x, family=sm.families.NegativeBinomial(alpha=alpha)).fit()
    table = _coefficient_table(model, exponentiate=True)
    table = table.rename(
        columns={
            "ratio": "irr",
            "ratio_ci_lower": "irr_ci_lower",
            "ratio_ci_upper": "irr_ci_upper",
        }
    )
    metrics = {
        "n": int(len(y)),
        "alpha": float(alpha),
        "aic": float(model.aic),
        "deviance": float(model.deviance),
        "llf": float(model.llf),
    }
    return {"model": model, "table": table, "metrics": metrics}


def fit_zero_inflated_negative_binomial(df: pd.DataFrame) -> dict[str, Any] | None:
    """Intercept-only zero-inflated negative binomial with estimated dispersion.

    This is the more principled count model for these data.  It is reported as a
    sensitivity analysis because the zero-inflation component is not modelled
    with covariates (the public data do not contain exposure or algorithm
    metadata).  Returns ``None`` if the optimiser does not converge.
    """
    x = prepare_design_matrix(df)
    y = df["total_engagement"].astype(float)
    exog_infl = sm.add_constant(pd.DataFrame(index=df.index), has_constant="add")
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)
            model = sm.ZeroInflatedNegativeBinomialP(
                y, x, exog_infl=exog_infl, inflation="logit"
            ).fit(disp=False, maxiter=300)
    except Exception:
        return None

    if not getattr(model, "mle_retvals", {}).get("converged", True):
        return None

    params = model.params
    bse = model.bse
    pvalues = model.pvalues
    conf = model.conf_int()
    rows = []
    for name in params.index:
        if name.startswith("inflate_") or name == "alpha":
            continue
        rows.append(
            {
                "variable": name,
                "beta": float(params[name]),
                "se": float(bse[name]),
                "z": float(params[name] / bse[name]),
                "p": float(pvalues[name]),
                "ci_lower": float(conf.loc[name, 0]),
                "ci_upper": float(conf.loc[name, 1]),
                "irr": float(np.exp(params[name])),
                "irr_ci_lower": float(np.exp(conf.loc[name, 0])),
                "irr_ci_upper": float(np.exp(conf.loc[name, 1])),
            }
        )
    table = pd.DataFrame(rows)
    metrics = {
        "n": int(len(y)),
        "alpha": float(params.get("alpha", np.nan)),
        "aic": float(model.aic),
        "llf": float(model.llf),
        "converged": True,
        "inflation": "intercept-only logit",
    }
    return {"model": model, "table": table, "metrics": metrics}


def sensitivity_thresholds(
    df: pd.DataFrame,
    *,
    n_random: int = 100,
    seed: int = RANDOM_STATE,
) -> dict[str, Any]:
    """Compare the primary outcome definition with alternative thresholds."""
    specs = [
        ("gt_q3", "E > Q3 (utama)", None),
        ("ge_q3", "E ≥ Q3", None),
        ("ge_p90", "E ≥ P90", None),
        ("random_top20", "20% teratas (tie acak)", 0.20),
        ("random_top25", "25% teratas (tie acak)", 0.25),
    ]
    rows = []
    details: dict[str, Any] = {}

    for rule, label, _fraction in specs:
        if rule.startswith("random"):
            draws = []
            for draw in range(n_random):
                result = fit_logistic(df, rule=rule, seed=seed + draw)
                table = result["table"].set_index("variable")
                draws.append(
                    {
                        "is_doom_or": table.loc["is_doom", "ratio"],
                        "is_doom_p": table.loc["is_doom", "p"],
                        "media_or": table.loc["has_media", "ratio"],
                        "word_or": table.loc["word_count", "ratio"],
                        "auc": result["metrics"]["auc"],
                        "events": result["metrics"]["events"],
                    }
                )
            frame = pd.DataFrame(draws)
            details[rule] = frame
            row = {
                "rule": rule,
                "label": label,
                "n_events": int(round(frame["events"].median())),
                "event_rate": float(frame["events"].median() / len(df)),
                "is_doom_or": float(frame["is_doom_or"].median()),
                "is_doom_or_low": float(frame["is_doom_or"].quantile(0.025)),
                "is_doom_or_high": float(frame["is_doom_or"].quantile(0.975)),
                "is_doom_p": float(frame["is_doom_p"].median()),
                "media_or": float(frame["media_or"].median()),
                "word_or": float(frame["word_or"].median()),
                "auc": float(frame["auc"].median()),
            }
        else:
            result = fit_logistic(df, rule=rule, seed=seed)
            table = result["table"].set_index("variable")
            row = {
                "rule": rule,
                "label": label,
                "n_events": result["metrics"]["events"],
                "event_rate": result["metrics"]["event_rate"],
                "is_doom_or": float(table.loc["is_doom", "ratio"]),
                "is_doom_or_low": float(table.loc["is_doom", "ratio"]),
                "is_doom_or_high": float(table.loc["is_doom", "ratio"]),
                "is_doom_p": float(table.loc["is_doom", "p"]),
                "media_or": float(table.loc["has_media", "ratio"]),
                "word_or": float(table.loc["word_count", "ratio"]),
                "auc": float(result["metrics"]["auc"]),
            }
        rows.append(row)

    return {"table": pd.DataFrame(rows), "random_draws": details}


def roc_and_calibration(
    predictions: pd.DataFrame,
) -> dict[str, Any]:
    """Return ROC and calibration arrays for the diagnostics figure."""
    fpr, tpr, _ = roc_curve(predictions["y"], predictions["probability"])
    auc = float(roc_auc_score(predictions["y"], predictions["probability"]))
    return {"fpr": fpr, "tpr": tpr, "auc": auc}
