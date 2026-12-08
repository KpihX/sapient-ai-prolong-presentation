"""Financial, unit-economics, scaling and cash-flow model for Sapient-AI.

Authored at exact slide figure dimensions (12.03 x 5.10 in @ 240 DPI) in the
shared dark deep-tech palette (theme.PALETTE). Never uses bbox_inches='tight'.
"""

from __future__ import annotations

import math
import pathlib
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
SCRIPTS = HERE.parent
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

import theme  # noqa: E402

FIGS = SCRIPTS.parent / "build" / "figs"
FIGS.mkdir(parents=True, exist_ok=True)
P = theme.PALETTE

# =============================================================================
# 1. Core workload & inference parameters (grounded in config.jsonc + live runs)
# =============================================================================
MSG_PER_DAY = 25              # pertinent messages / working day / user
WORKDAYS_PER_MONTH = 22
EVENTS_PER_USER_MONTH = MSG_PER_DAY * WORKDAYS_PER_MONTH   # 550 events/user/mo
PEAK_SHARE = 0.30             # 30% of daily traffic arrives in 08:00-09:00 rush
LAMBDA_PEAK_RPM = (MSG_PER_DAY * PEAK_SHARE) / 60.0        # 0.125 req/min/user

TOKENS_IN_PER_EVENT = 650     # system prompt (~380) + msg (~150) + context (~120)
TOKENS_OUT_PER_EVENT = 130    # strict JSON output (category, summary, calendar_patch)
TIN_MONTH_M = (EVENTS_PER_USER_MONTH * TOKENS_IN_PER_EVENT) / 1e6     # 0.3575 M tok
TOUT_MONTH_M = (EVENTS_PER_USER_MONTH * TOKENS_OUT_PER_EVENT) / 1e6   # 0.0715 M tok

# Safety factor to avoid HTTP 429 / queueing spikes
ETA = 0.70

# Regime 1: Free Tier (NVIDIA NIM ~40 RPM, no SLA)
FREE_RPM = 40.0
N_MAX_FREE = int(math.floor(ETA * FREE_RPM / LAMBDA_PEAK_RPM))  # 224 users

# Regime 2: Paid API (8-9B / Flash-Lite class: ~0.095 EUR/M in, ~0.38 EUR/M out)
PRICE_IN_EUR_M = 0.095
PRICE_OUT_EUR_M = 0.380
C_LLM_API_PER_USER = TIN_MONTH_M * PRICE_IN_EUR_M + TOUT_MONTH_M * PRICE_OUT_EUR_M  # ~0.061 EUR
C_INFRA_FIXED_CLOUD = 120.0   # VPS Docker (MongoDB, n8n, FastAPI, monitoring, backups)
C_INFRA_VAR_USER = 0.35       # Baileys session RAM + MongoDB storage per user
C_VAR_API_USER = C_LLM_API_PER_USER + C_INFRA_VAR_USER  # ~0.411 EUR/user/month

# Regime 3: Local Sovereign LLM (8B-9B Q4_K_M on Mac Mini M4 Pro 48GB)
MAC_CAPEX_EUR = 2200.0
MAC_AMORT_MONTHS = 36
MAC_ELEC_EUR_MONTH = 12.0
MAC_MONTHLY_NODE = MAC_CAPEX_EUR / MAC_AMORT_MONTHS + MAC_ELEC_EUR_MONTH  # ~73.1 EUR/node/mo
MAC_RPM_NODE = 20.0           # ~50 tok/s -> ~3.0s/req -> 20 req/min/node
N_PER_MAC_NODE = int(math.floor(ETA * MAC_RPM_NODE / LAMBDA_PEAK_RPM))    # 112 users/node

# =============================================================================
# 2. Pricing, Demand Elasticity & 24-Month Corporate Finance Model
# =============================================================================
USERS_PER_SCHOOL = 55
PRICE_SCHOOL_MONTH = 290.0    # ~5.27 EUR/user/month (annual: 3 200 EUR/yr)
PRICE_SCHOOL_ANNUAL = 3200.0
REVENUE_PER_USER = PRICE_SCHOOL_MONTH / USERS_PER_SCHOOL

# Logistic B2B school demand curve (inelastic below 350 EUR budget threshold, elastic above)
# Q(p) = Q_max / (1 + exp(k * (p - p0)))
Q_MAX_SCHOOLS = 120.0
DEMAND_K = 0.0115
DEMAND_P0 = 430.0


def demand_schools(price: np.ndarray) -> np.ndarray:
    return Q_MAX_SCHOOLS / (1.0 + np.exp(DEMAND_K * (price - DEMAND_P0)))


def price_elasticity(price: np.ndarray) -> np.ndarray:
    """Point elasticity |epsilon_p| = - (p / Q) * dQ/dp for logistic demand."""
    exp_term = np.exp(DEMAND_K * (price - DEMAND_P0))
    return DEMAND_K * price * (exp_term / (1.0 + exp_term))


def cost_api_monthly(n_users: np.ndarray) -> np.ndarray:
    return C_INFRA_FIXED_CLOUD + C_VAR_API_USER * n_users


def cost_local_monthly(n_users: np.ndarray) -> np.ndarray:
    nodes = np.ceil(n_users / N_PER_MAC_NODE)
    return C_INFRA_FIXED_CLOUD + nodes * MAC_MONTHLY_NODE + C_INFRA_VAR_USER * n_users


def simulate_24m() -> dict[str, np.ndarray]:
    """24-month realistic bootstrapped ramp (schools, MRR, costs, monthly vs annual cash-flow)."""
    months = np.arange(1, 25)
    # 2 free pilots M1-M2, first 3 paying schools M3, then +2/mo -> +3/mo -> 48 schools at M24
    new_schools = np.array([
        0, 0, 3, 2, 2, 2, 2, 2, 2, 2, 2, 2,
        2, 2, 2, 2, 2, 2, 3, 3, 3, 3, 3, 3,
    ], dtype=float)
    schools = np.cumsum(new_schools)
    users = schools * USERS_PER_SCHOOL

    # Fixed operating costs: lean founder/dev M1-M12 (2 750 EUR/mo incl. infra+tools),
    # +1 Ops/Sales from M13 (5 750 EUR/mo)
    fixed_costs = np.where(months <= 12, 2750.0, 5750.0)
    var_costs_api = users * C_VAR_API_USER
    total_costs_api = fixed_costs + var_costs_api
    rev_monthly = schools * PRICE_SCHOOL_MONTH

    # Model 1: Free Tier (hits hard cap at ~224 users = 4 schools at M4 -> growth capped!)
    schools_free = np.minimum(schools, 4.0)
    rev_free = schools_free * PRICE_SCHOOL_MONTH
    cf_free = rev_free - fixed_costs
    cf_free[0] -= 1500.0
    cum_free = np.cumsum(cf_free)

    # Model 2a: Paid Cloud API (monthly billing)
    cf_api_monthly = rev_monthly - total_costs_api
    cf_api_monthly[0] -= 2500.0
    cum_api_monthly = np.cumsum(cf_api_monthly)

    # Model 2b: Paid Cloud API (annual billing paid upfront -> cash collected in advance)
    cash_in_annual = np.zeros(24, dtype=float)
    for i in range(24):
        cash_in_annual[i] += new_schools[i] * PRICE_SCHOOL_ANNUAL
        if i >= 12:
            cash_in_annual[i] += new_schools[i - 12] * PRICE_SCHOOL_ANNUAL
    cf_api_annual = cash_in_annual - total_costs_api
    cf_api_annual[0] -= 2500.0
    cum_api_annual = np.cumsum(cf_api_annual)

    # Model 3: Sovereign On-Premise (Mac Mini M4 Pro: high fixed hardware CAPEX per 112 users,
    # very low variable cost: electricity + maintenance ~0.11 EUR/user/mo)
    nodes_needed = np.maximum(1.0, np.ceil(users / N_PER_MAC_NODE))
    new_nodes = np.diff(np.concatenate([[0.0], nodes_needed]))
    hw_capex = new_nodes * MAC_CAPEX_EUR
    var_costs_local = users * 0.11 + nodes_needed * MAC_ELEC_EUR_MONTH
    cf_local = rev_monthly - (fixed_costs + var_costs_local + hw_capex)
    cf_local[0] -= 2500.0
    cum_local = np.cumsum(cf_local)

    return {
        "months": months,
        "schools": schools,
        "rev_monthly": rev_monthly,
        "fixed_costs": fixed_costs,
        "total_costs_api": total_costs_api,
        "cum_free": cum_free,
        "cum_api_monthly": cum_api_monthly,
        "cum_api_annual": cum_api_annual,
        "cum_local": cum_local,
    }


def _style_ax(ax) -> None:
    ax.set_facecolor(P["surface"])
    for spine in ("top", "right"):
        ax.spines[spine].set_visible(False)
    for spine in ("left", "bottom"):
        ax.spines[spine].set_color(P["border"])
        ax.spines[spine].set_linewidth(1.0)
    ax.tick_params(colors=P["muted"], labelsize=8.8)
    ax.grid(True, color=P["border"], alpha=0.45, linewidth=0.7, linestyle="--")


def fig_unit_economics_scaling() -> pathlib.Path:
    """Annex A1: Cost scaling C(N) (Free vs API vs Mac Mini) + Demand & Elasticity."""
    W, H = 12.03, 5.10
    fig = plt.figure(figsize=(W, H), dpi=240, facecolor=P["paper"])
    ax1 = fig.add_axes([0.065, 0.14, 0.415, 0.74])
    ax2 = fig.add_axes([0.565, 0.14, 0.405, 0.74])
    _style_ax(ax1)
    _style_ax(ax2)

    # --- Left panel: Scaling cost C(N) ---
    n = np.linspace(10, 1200, 400)
    c_api = cost_api_monthly(n)
    c_loc = cost_local_monthly(n)

    ax1.plot(n, c_api, color=P["teal"], lw=2.4, label="API payante (120 € + 0,41 €/user)")
    ax1.plot(n, c_loc, color=P["amber"], lw=2.2, label="Local Mac Mini M4 Pro (K = ceil(N/112))")
    ax1.axvline(N_MAX_FREE, color=P["coral"], lw=1.6, ls="--")
    ax1.axvspan(0, N_MAX_FREE, color=P["coral"], alpha=0.08)
    ax1.text(
        N_MAX_FREE + 18, 1280,
        f"Plafond Gratuit\nN_max ≈ {N_MAX_FREE} users\n(40 req/min, non garanti)",
        color=P["coral"], fontsize=8.3, fontweight="bold", va="top",
    )
    ax1.annotate(
        "API 9B < Local en coût pur\n(Local = levier RGPD on-prem)",
        xy=(820, cost_api_monthly(np.array([820.0]))[0]),
        xytext=(540, 220),
        color=P["teal"], fontsize=8.2, fontweight="bold",
        arrowprops=dict(arrowstyle="->", color=P["teal"], lw=1.2),
    )

    ax1.set_title("Coût mensuel infra + IA selon N utilisateurs", color=P["ink"], fontsize=11.0, fontweight="bold", pad=10)
    ax1.set_xlabel("Utilisateurs actifs N (550 évts / user / mois)", color=P["body"], fontsize=9.2)
    ax1.set_ylabel("Coût mensuel total (€ / mois)", color=P["body"], fontsize=9.2)
    ax1.set_xlim(0, 1200)
    ax1.set_ylim(0, 1450)
    leg1 = ax1.legend(loc="upper left", frameon=True, facecolor=P["paper"], edgecolor=P["border"], fontsize=8.0)
    for t in leg1.get_texts():
        t.set_color(P["ink"])

    # --- Right panel: Demand curve, Revenue & Price Elasticity ---
    p = np.linspace(100, 650, 300)
    q = demand_schools(p)
    rev_k = (p * q) / 1000.0  # kEUR/month
    eps = price_elasticity(p)

    ax2.plot(p, rev_k, color=P["teal"], lw=2.4, label="Revenu potentiel (k€/mois)")
    ax2_r = ax2.twinx()
    ax2_r.plot(p, eps, color=P["indigo"], lw=1.9, ls="-.", label="|Élasticité-prix ε_p|")
    ax2_r.axhline(1.0, color=P["muted"], lw=1.0, ls=":")
    ax2_r.spines["top"].set_visible(False)
    ax2_r.spines["right"].set_color(P["border"])
    ax2_r.tick_params(colors=P["indigo"], labelsize=8.5)
    ax2_r.set_ylabel("|Élasticité-prix ε_p|", color=P["indigo"], fontsize=9.0)
    ax2_r.set_ylim(0, 6.0)

    # Mark optimal chosen price = 290 EUR/month
    rev_290 = float(PRICE_SCHOOL_MONTH * demand_schools(np.array([PRICE_SCHOOL_MONTH]))[0] / 1000.0)
    eps_290 = float(price_elasticity(np.array([PRICE_SCHOOL_MONTH]))[0])
    ax2.axvline(PRICE_SCHOOL_MONTH, color=P["amber"], lw=1.8, ls="--")
    ax2.scatter([PRICE_SCHOOL_MONTH], [rev_290], color=P["amber"], s=55, zorder=6)
    ax2.text(
        PRICE_SCHOOL_MONTH - 175, rev_290 + 3.2,
        f"Prix cible : 290 €/mois\n(|ε_p| ≈ {eps_290:.2f} < 1, zone inélastique)",
        color=P["amber"], fontsize=8.2, fontweight="bold",
    )
    ax2.text(465, 9.2, "Zone élastique\n(|ε_p| > 1 : appel d'offres)", color=P["muted"], fontsize=7.8)

    ax2.set_title("Demande B2B Éducation, revenu et élasticité-prix", color=P["ink"], fontsize=11.0, fontweight="bold", pad=10)
    ax2.set_xlabel("Prix mensuel par établissement (€ / mois)", color=P["body"], fontsize=9.2)
    ax2.set_ylabel("Revenu mensuel potentiel (k€ / mois)", color=P["teal"], fontsize=9.2)
    ax2.set_xlim(100, 650)
    ax2.set_ylim(0, 38)

    lines1, labels1 = ax2.get_legend_handles_labels()
    lines2, labels2 = ax2_r.get_legend_handles_labels()
    leg2 = ax2.legend(lines1 + lines2, labels1 + labels2, loc="upper right",
                      frameon=True, facecolor=P["paper"], edgecolor=P["border"], fontsize=7.8)
    for t in leg2.get_texts():
        t.set_color(P["ink"])

    out = FIGS / "unit_economics_scaling.png"
    fig.savefig(out, dpi=240)
    plt.close(fig)
    print(f"[fig] {out}")
    return out


def fig_cashflow_24m() -> pathlib.Path:
    """Slide 5: Single full-width 24-month Cumulative Cash-Flow comparing the 3 models."""
    sim = simulate_24m()
    m = sim["months"]

    W, H = 12.03, 5.10
    fig = plt.figure(figsize=(W, H), dpi=240, facecolor=P["paper"])
    ax = fig.add_axes([0.075, 0.14, 0.895, 0.76])
    _style_ax(ax)

    cf_ann = sim["cum_api_annual"] / 1000.0
    cf_api = sim["cum_api_monthly"] / 1000.0
    cf_loc = sim["cum_local"] / 1000.0
    cf_fre = sim["cum_free"] / 1000.0

    ax.axhline(0, color=P["muted"], lw=1.3)
    ax.plot(m, cf_ann, color=P["teal_dark"], lw=2.8, marker="s", ms=4.0,
            label="Modèle Cloud API (paiement annuel d'avance) : fixes bas, variable 0,41 €/user")
    ax.plot(m, cf_api, color=P["teal"], lw=2.6, marker="o", ms=4.0,
            label="Modèle Cloud API (paiement mensuel) : fixes bas, variable 0,41 €/user")
    ax.plot(m, cf_loc, color=P["amber"], lw=2.5, marker="^", ms=4.2,
            label="Modèle Souverain Local (Mac Mini M4 Pro) : fixes matériels élevés, variable 0,11 €/user")
    ax.plot(m, cf_fre, color=P["coral"], lw=2.0, ls="--",
            label="Modèle Gratuit (plafonné à ~224 users / 4 écoles) : non viable en croissance")

    ax.fill_between(m, cf_loc, 0, where=(cf_loc < 0), color=P["amber"], alpha=0.08)

    # Key annotations
    min_api_i = int(np.argmin(cf_api))
    min_loc_i = int(np.argmin(cf_loc))
    min_ann_i = int(np.argmin(cf_ann))

    ax.annotate(
        f"API annuel : creux {cf_ann[min_ann_i]:.1f} k€\n(retour positif dès M4)",
        xy=(m[min_ann_i], cf_ann[min_ann_i]),
        xytext=(3.8, 36.0),
        color=P["teal_dark"], fontsize=8.8, fontweight="bold",
        arrowprops=dict(arrowstyle="->", color=P["teal_dark"], lw=1.3),
    )
    ax.annotate(
        f"API mensuel : creux {cf_api[min_api_i]:.1f} k€\n(fonds propres ~13 k€, équilibre M15)",
        xy=(m[min_api_i], cf_api[min_api_i]),
        xytext=(11.2, 10.0),
        color=P["teal"], fontsize=8.6, fontweight="bold",
        arrowprops=dict(arrowstyle="->", color=P["teal"], lw=1.3),
    )
    ax.annotate(
        f"Souverain Mac Mini : creux {cf_loc[min_loc_i]:.1f} k€\n(achats matériel par paliers de 112 users)",
        xy=(m[min_loc_i], cf_loc[min_loc_i]),
        xytext=(1.6, -54.0),
        color=P["amber"], fontsize=8.6, fontweight="bold",
        arrowprops=dict(arrowstyle="->", color=P["amber"], lw=1.3),
    )
    ax.text(
        15.2, -73.0,
        "Gratuit : bloqué à 4 écoles\n(trésorerie en chute libre)",
        color=P["coral"], fontsize=8.4, fontweight="bold",
    )

    ax.set_title("Courbe de Cash-Flow cumulée sur 24 mois : comparaison des 3 modèles",
                 color=P["ink"], fontsize=12.0, fontweight="bold", pad=12)
    ax.set_xlabel("Mois (M1 à M24  |  2 pilotes M1-M2 puis croissance vers 51 écoles)", color=P["body"], fontsize=9.5)
    ax.set_ylabel("Trésorerie cumulée (k€)", color=P["body"], fontsize=9.5)
    ax.set_xlim(1, 24)
    ax.set_ylim(-82, 120)
    leg = ax.legend(loc="upper left", frameon=True, facecolor=P["paper"], edgecolor=P["border"], fontsize=8.5)
    for t in leg.get_texts():
        t.set_color(P["ink"])

    out = FIGS / "cashflow_24m.png"
    fig.savefig(out, dpi=240)
    plt.close(fig)
    print(f"[fig] {out}")
    return out


def print_summary() -> None:
    sim = simulate_24m()
    be_idx = int(np.argmax(sim["rev_monthly"] >= sim["total_costs_api"]))
    print("\n=== SAPIENT-AI ECONOMICS SUMMARY ===")
    print(f"Tokens/user/month : {TIN_MONTH_M*1000:.1f}k in + {TOUT_MONTH_M*1000:.1f}k out ({EVENTS_PER_USER_MONTH} events)")
    print(f"Free tier ceiling : {N_MAX_FREE} users (40 RPM, eta={ETA})")
    print(f"Paid API var cost : {C_VAR_API_USER:.3f} EUR/user/mo (LLM {C_LLM_API_PER_USER:.3f} + Infra {C_INFRA_VAR_USER:.2f})")
    print(f"Local Mac Mini M4 : {N_PER_MAC_NODE} users/node, {MAC_MONTHLY_NODE:.1f} EUR/node/mo")
    print(f"Pricing           : {PRICE_SCHOOL_MONTH:.0f} EUR/mo/school ({REVENUE_PER_USER:.2f} EUR/user, gross margin {(1-C_VAR_API_USER/REVENUE_PER_USER)*100:.1f}%)")
    print(f"Break-even (API)  : M{sim['months'][be_idx]} ({int(sim['schools'][be_idx])} schools)")
    print(f"Cash troughs      : API annual {sim['cum_api_annual'].min()/1000:.1f} kEUR | API monthly {sim['cum_api_monthly'].min()/1000:.1f} kEUR | Local Mac Mini {sim['cum_local'].min()/1000:.1f} kEUR")


ALL = [fig_unit_economics_scaling, fig_cashflow_24m]

if __name__ == "__main__":
    for fn in ALL:
        fn()
    print_summary()
