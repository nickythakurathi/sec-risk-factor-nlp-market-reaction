from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd
import statsmodels.api as sm


FEATURES = ["net_sentiment", "uncertainty_ratio", "litigious_ratio", "log_total_words"]
TARGETS = ["ret_1d_fwd", "ret_5d_fwd"]


def run_model(df: pd.DataFrame, target: str) -> tuple[pd.DataFrame, dict]:
    use_cols = FEATURES + [target]
    model_df = df[use_cols].dropna().copy()

    X = sm.add_constant(model_df[FEATURES])
    y = model_df[target]

    model = sm.OLS(y, X).fit()

    coef_df = pd.DataFrame(
        {
            "model": target,
            "term": model.params.index,
            "coef": model.params.values,
            "std_err": model.bse.values,
            "t_value": model.tvalues.values,
            "p_value": model.pvalues.values,
            "conf_low": model.conf_int()[0].values,
            "conf_high": model.conf_int()[1].values,
        }
    )

    summary_row = {
        "model": target,
        "n_obs": int(model.nobs),
        "r_squared": float(model.rsquared),
        "adj_r_squared": float(model.rsquared_adj),
        "f_statistic": float(model.fvalue) if model.fvalue is not None else None,
        "f_pvalue": float(model.f_pvalue) if model.f_pvalue is not None else None,
    }

    return coef_df, summary_row


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--input-csv",
        default="data/processed/risk_factor_market_analysis_dataset.csv",
    )
    parser.add_argument(
        "--results-csv",
        default="data/results/ols_regression_coefficients.csv",
    )
    parser.add_argument(
        "--summary-csv",
        default="data/results/ols_model_summary.csv",
    )
    args = parser.parse_args()

    df = pd.read_csv(args.input_csv)

    all_results = []
    all_summaries = []

    for target in TARGETS:
        coef_df, summary_row = run_model(df, target)
        all_results.append(coef_df)
        all_summaries.append(summary_row)

    results_df = pd.concat(all_results, ignore_index=True)
    summary_df = pd.DataFrame(all_summaries)

    Path(args.results_csv).parent.mkdir(parents=True, exist_ok=True)
    Path(args.summary_csv).parent.mkdir(parents=True, exist_ok=True)

    results_df.to_csv(args.results_csv, index=False)
    summary_df.to_csv(args.summary_csv, index=False)

    print("Saved coefficients to:", args.results_csv)
    print("Saved model summary to:", args.summary_csv)


if __name__ == "__main__":
    main()
