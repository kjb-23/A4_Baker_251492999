"""Worked example: Daymet basin-average daily precipitation over the Nith River against London CS annual 24-hour maxima.
Reads data/raw/, writes figures/compare.png and results/compare_table.csv. Runs in a few seconds."""
import os, sys, numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
sys.path.insert(0, os.path.dirname(__file__))
from a4_compare import align, bias_table, bootstrap_ci, gumbel_quantile, mann_kendall, annual_max
SEED = 9535
ROOT = os.path.join(os.path.dirname(__file__), "..")
RAW, FIG, RES = (os.path.join(ROOT, d) for d in ("data/raw", "figures", "results"))

def main():
    os.makedirs(FIG, exist_ok=True); os.makedirs(RES, exist_ok=True)
    dm = pd.read_csv(os.path.join(RAW, "daymet_43.283_-79.883_1999_2023.csv"))
    dm["date"] = pd.to_datetime(dm.year.astype(str), format="%Y") + pd.to_timedelta(dm.yday - 1, unit="D")
    am = annual_max(dm, "prcp"); am = am[am.days >= 0.9 * 365]            # completeness rule for an annual statistic
    eccc = pd.read_csv(os.path.join(RAW, "eccc_daily_6153301_1999_2023.csv"))
    eccc["date"] = pd.to_datetime(eccc["LOCAL_DATE"])
    eccc["TOTAL_PRECIPITATION"] = pd.to_numeric(eccc["TOTAL_PRECIPITATION"], errors="coerce")
    obs_am = annual_max(eccc, "TOTAL_PRECIPITATION")
    obs = obs_am[obs_am.days >= 0.9 * 365]["annual_max"]
    df = align(obs, am["annual_max"])
    bt = bias_table(df.a, df.b); ci = bootstrap_ci((df.b - df.a).values, seed=SEED)
    q10 = (gumbel_quantile(df.a, 10), gumbel_quantile(df.b, 10)); mk = (mann_kendall(df.a.values), mann_kendall(df.b.values))
    table = pd.DataFrame([dict(common_years=bt["n"], first_year=int(df.index.min()), last_year=int(df.index.max()), mean_station_mm=bt["mean_obs"], mean_grid_mm=bt["mean_grid"],
                               bias_mm=bt["bias"], bias_lo=ci[1], bias_hi=ci[2], ratio=bt["ratio"], pearson=bt["pearson"], rmse_mm=bt["rmse"],
                               gumbel10_station_mm=q10[0], gumbel10_grid_mm=q10[1], sen_station=mk[0]["sen_slope"], sen_grid=mk[1]["sen_slope"], mk_p_station=mk[0]["p"], mk_p_grid=mk[1]["p"])])
    table.round(3).T.to_csv(os.path.join(RES, "compare_table.csv"), header=["value"])

# --- plot --- #
    fig, ax = plt.subplots(1, 2, figsize=(10, 3.8))
    ax[0].plot(df.index, df.a, "o-", ms=4, lw=1, label="Hamilton RBG CS (6153301)")
    ax[0].plot(df.index, df.b, "s-", ms=4, lw=1, label="Daymet V4 R1 (1 km cell)")
    ax[0].set_xlabel("year")
    ax[0].set_ylabel("annual maximum (mm)")
    ax[0].set_ylim(20, 70)

    m = max(df.a.max(), df.b.max()) * 1.08
    ax[1].scatter(df.a, df.b, s=18)
    ax[1].plot([0, m], [0, m], color="grey", lw=0.8)
    ax[1].set_xlim(0, m)
    ax[1].set_ylim(0, m)
    ax[1].set_xlabel("station annual maximum (mm)")
    ax[1].set_ylabel("gridded annual maximum (mm)")

    handles, labels = ax[0].get_legend_handles_labels()
    fig.suptitle("Annual Maximum Daily Precipitation: Hamilton RBG CS vs. Daymet V4 R1 (1999–2023)", y=0.98, fontsize=10.5)
    fig.legend(handles, labels, loc="upper center", bbox_to_anchor=(0.5, 0.92), ncol=2, fontsize=8.5, frameon=False)
    fig.tight_layout(rect=[0, 0, 1, 0.85])
    fig.savefig(os.path.join(FIG, "compare.png"), dpi=160, bbox_inches="tight")
    
    # ---- checks ----
    assert len(df) >= 5, "fewer than five common years"
    assert os.path.exists(os.path.join(FIG, "compare.png")) and os.path.exists(os.path.join(RES, "compare_table.csv")), "outputs missing"
    assert np.isfinite(table.to_numpy(dtype=float)).all(), "non-finite number in the results table"
    assert (df.a >= 0).all() and (df.b >= 0).all(), "negative precipitation values detected"
    assert q10[0] > df.a.mean() and q10[1] > df.b.mean(), "10-year return level must exceed mean annual max"
    print("done:", os.path.join(FIG, "compare.png"), os.path.join(RES, "compare_table.csv"))

if __name__ == "__main__":
    main()
