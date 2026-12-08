"""Exact-size bespoke figures for the Sapient.AI Prolong interview deck.

Every figure is authored at the exact target box dimensions in inches
and uses theme.PALETTE so slide and figure share one visual system.
Never use bbox_inches='tight'.
"""

from __future__ import annotations

import pathlib
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

HERE = pathlib.Path(__file__).resolve().parent
SCRIPTS = HERE.parent
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

import theme  # noqa: E402

FIGS = SCRIPTS.parent / "build" / "figs"
FIGS.mkdir(parents=True, exist_ok=True)
P = theme.PALETTE


def _box(ax, x, y, w, h, title, subtitle="", *, fc=P["surface"], ec=P["border"],
         title_color=P["ink"], sub_color=P["body"], lw=1.4, title_size=10.5, sub_size=8.6,
         title_y=0.67, sub_y=0.30):
    patch = FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0.02,rounding_size=0.09",
        facecolor=fc, edgecolor=ec, linewidth=lw, zorder=3
    )
    ax.add_patch(patch)
    if subtitle:
        ax.text(x + w / 2, y + h * title_y, title, ha="center", va="center",
                fontsize=title_size, fontweight="bold", color=title_color,
                family="sans-serif", zorder=4)
        ax.text(x + w / 2, y + h * sub_y, subtitle, ha="center", va="center",
                fontsize=sub_size, color=sub_color, family="sans-serif",
                linespacing=1.28, zorder=4)
    else:
        ax.text(x + w / 2, y + h / 2, title, ha="center", va="center",
                fontsize=title_size, fontweight="bold", color=title_color,
                family="sans-serif", zorder=4)


def _lane(ax, x, y, w, h, label, *, fc, ec, label_color):
    patch = FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0.02,rounding_size=0.11",
        facecolor=fc, edgecolor=ec, linewidth=1.2, zorder=1
    )
    ax.add_patch(patch)
    ax.text(x + 0.16, y + h - 0.24, label, ha="left", va="center",
            fontsize=8.8, fontweight="bold", color=label_color,
            family="sans-serif", zorder=2)


def _arrow(ax, x1, y1, x2, y2, *, color=P["muted"], rad=0.0, lw=1.6, ls="-"):
    arr = FancyArrowPatch(
        (x1, y1), (x2, y2),
        arrowstyle="-|>,head_length=6.5,head_width=4.0",
        connectionstyle=f"arc3,rad={rad}",
        color=color, linewidth=lw, linestyle=ls, zorder=5
    )
    ax.add_patch(arr)


def fig_architecture_pipeline() -> pathlib.Path:
    """Slide 3: End-to-end Sapient.AI architecture (12.03 x 4.82 in)."""
    W, H = 12.03, 4.82
    fig = plt.figure(figsize=(W, H), dpi=240, facecolor=P["paper"])
    ax = fig.add_axes([0.005, 0.01, 0.99, 0.98])
    ax.set_facecolor(P["paper"])
    ax.set_xlim(0, W)
    ax.set_ylim(0, H)
    ax.axis("off")

    # 4 vertical swimlanes spanning full 12.03 in width
    # Lane 1: 0.08..2.58 (w=2.50)
    # Lane 2: 2.86..6.56 (w=3.70)
    # Lane 3: 6.84..9.24 (w=2.40)
    # Lane 4: 9.52..11.95 (w=2.43)
    _lane(ax, 0.08, 0.14, 2.50, 4.54, "1. INGESTION", fc="#0F172A", ec=P["border"], label_color=P["muted"])
    _lane(ax, 2.86, 0.14, 3.70, 4.54, "2. ORCHESTRATION n8n & IA", fc="#131632", ec="#4338CA", label_color=P["indigo"])
    _lane(ax, 6.84, 0.14, 2.40, 4.54, "3. STOCKAGE & API", fc="#0C1E35", ec="#0284C7", label_color=P["blue"])
    _lane(ax, 9.52, 0.14, 2.43, 4.54, "4. SURFACE PRODUIT", fc="#0B252E", ec="#0E7490", label_color=P["teal"])

    # Lane 1: Sources
    _box(ax, 0.24, 3.16, 2.18, 1.04, "Email (Gmail OAuth2)", "Poller 12 s par utilisateur\n(avis, réunions, urgences)",
         fc=P["surface"], ec=P["border"], title_size=10.0, sub_size=8.3)
    _box(ax, 0.24, 1.78, 2.18, 1.08, "WhatsApp Bridge", "Baileys multi-session QR\nRelais temps réel -> webhook",
         fc=P["surface"], ec=P["teal_dark"], title_color=P["teal_dark"], title_size=10.0, sub_size=8.3)
    _box(ax, 0.24, 0.40, 2.18, 1.08, "Google Calendar", "Sync bidirectionnelle OAuth2\n& demo seed / reset",
         fc=P["surface"], ec=P["border"], title_size=10.0, sub_size=8.3)

    # Lane 2: n8n + LLM pipeline
    _box(ax, 3.04, 3.44, 3.34, 0.78, "Normalisation (normalize-*)", "Schéma canonique unique + dédup + horodatage",
         fc=P["surface"], ec=P["indigo"], title_color=P["ink"], title_size=10.0, sub_size=8.3)
    _box(ax, 3.04, 2.40, 3.34, 0.78, "Enrichissement & pre-classify", "Jointure staff_directory + family_directory",
         fc=P["surface"], ec=P["indigo"], title_color=P["ink"], title_size=10.0, sub_size=8.3)
    _box(ax, 3.04, 1.36, 3.34, 0.78, "Classification NVIDIA NIM", "inferred_receivers + urgence + calendar_patch",
         fc=P["surface"], ec=P["indigo"], title_color=P["indigo"], title_size=10.0, sub_size=8.3)
    _box(ax, 3.04, 0.36, 3.34, 0.74, "Parse & Validate Event", "Validation stricte JSON + fallback FR/EN",
         fc=P["amber_soft"], ec=P["amber"], title_color=P["amber"], title_size=10.0, sub_size=8.3)

    # Lane 3: Storage & REST API (MongoDB + API REST, zero unused vector DB)
    _box(ax, 7.00, 2.70, 2.08, 1.48, "MongoDB", "school_events\nusers / RBAC\nstaff & families",
         fc=P["surface"], ec=P["blue"], title_color=P["blue"], title_size=10.2, sub_size=8.4, title_y=0.75, sub_y=0.34)
    _box(ax, 7.00, 0.54, 2.08, 1.48, "API REST FastAPI", "GET /brief, /feed, /event\nPOST /dashboard/action\n/api/me/google/calendar",
         fc=P["surface"], ec=P["teal"], title_color=P["teal"], title_size=10.0, sub_size=8.3, title_y=0.75, sub_y=0.34)

    # Lane 4: Product Surface & HITL
    _box(ax, 9.68, 2.98, 2.11, 1.22, "Sapient-AI Web", "React + Vite + TypeScript\nHome / Inbox / Tasks\nCalendar + Wellbeing",
         fc=P["surface"], ec=P["teal"], title_color=P["teal"], title_size=10.0, sub_size=8.2, title_y=0.76, sub_y=0.36)
    _box(ax, 9.68, 1.56, 2.11, 1.14, "Validation HITL", "Dialogue calendar_patch\nConfirmation humaine\navant écriture agenda",
         fc=P["amber_soft"], ec=P["amber"], title_color=P["amber"], title_size=10.0, sub_size=8.2, title_y=0.75, sub_y=0.34)
    _box(ax, 9.68, 0.40, 2.11, 0.88, "Actions & État", "handled / archive -> API",
         fc=P["surface"], ec=P["border"], title_color=P["ink"], title_size=9.8, sub_size=8.3)

    # Arrows: Lane 1 -> Lane 2
    _arrow(ax, 2.44, 3.70, 3.02, 3.84, color=P["muted"])
    _arrow(ax, 2.44, 2.34, 3.02, 3.74, color=P["teal"])
    _arrow(ax, 2.44, 0.96, 3.02, 3.62, color=P["muted"])

    # Arrows: inside Lane 2
    _arrow(ax, 4.71, 3.42, 4.71, 3.20, color=P["indigo"])
    _arrow(ax, 4.71, 2.38, 4.71, 2.16, color=P["indigo"])
    _arrow(ax, 4.71, 1.34, 4.71, 1.12, color=P["indigo"])

    # Arrows: Lane 2 -> Lane 3
    _arrow(ax, 6.40, 0.74, 6.98, 3.38, color=P["blue"], rad=-0.08)

    # Straight arrow: MongoDB -> API REST (clean vertical, no Qdrant in between!)
    _arrow(ax, 8.04, 2.68, 8.04, 2.04, color=P["blue"])

    # Arrows: Lane 3 <-> Lane 4
    _arrow(ax, 9.10, 1.24, 9.66, 3.45, color=P["teal"], rad=-0.10)
    _arrow(ax, 10.74, 2.96, 10.74, 2.72, color=P["amber"])
    _arrow(ax, 10.74, 1.54, 10.74, 1.30, color=P["teal"])
    _arrow(ax, 9.66, 0.84, 9.10, 0.84, color=P["teal_dark"])

    out = FIGS / "architecture_pipeline.png"
    fig.savefig(out, dpi=240)
    plt.close(fig)
    print(f"[fig] {out}")
    return out


def fig_hitl_decision_flow() -> pathlib.Path:
    """Slide 4: Strict HITL decision flow + calendar_patch contract (7.33 x 4.75 in)."""
    W, H = 7.33, 4.75
    fig = plt.figure(figsize=(W, H), dpi=240, facecolor=P["paper"])
    ax = fig.add_axes([0.008, 0.01, 0.984, 0.98])
    ax.set_facecolor(P["paper"])
    ax.set_xlim(0, W)
    ax.set_ylim(0, H)
    ax.axis("off")

    # Top entry node
    _box(ax, 1.25, 3.92, 4.83, 0.72, "Message normalisé & classifié par LLM",
         "Contrat explicite : assist.calendar_patch",
         fc=P["indigo_soft"], ec=P["indigo"], title_color=P["indigo"], title_size=10.4, sub_size=8.8)

    # Scenario A (left)
    _box(ax, 0.12, 2.48, 3.38, 1.06, "Scénario A : Informationnel",
         "should_render = false\nRésumé court + notification Inbox\nAucune mutation d'agenda",
         fc=P["surface"], ec=P["teal"], title_color=P["teal"], title_size=10.0, sub_size=8.3,
         title_y=0.77, sub_y=0.33)

    # Scenario B (right)
    _box(ax, 3.83, 2.48, 3.38, 1.06, "Scénario B : Impact agenda",
         "should_render = true\nDate / horaire / salle / titre typés\nOuverture dialogue de revue",
         fc=P["amber_soft"], ec=P["amber"], title_color=P["amber"], title_size=10.0, sub_size=8.3,
         title_y=0.77, sub_y=0.33)

    # HITL validation gate
    _box(ax, 3.83, 1.32, 3.38, 0.88, "Validation humaine (HITL)",
         "L'utilisateur vérifie et confirme\n-> Overlay + Google Calendar",
         fc=P["surface"], ec=P["amber"], title_color=P["amber"], title_size=10.0, sub_size=8.4,
         title_y=0.70, sub_y=0.30)

    # Action / Governance state
    _box(ax, 0.12, 1.32, 3.38, 0.88, "Suivi & Gouvernance",
         "POST /dashboard/action (handled / archive)\nWorkflows publiés vs Demo Seed / Reset",
         fc=P["surface"], ec=P["border"], title_color=P["ink"], title_size=10.0, sub_size=8.3,
         title_y=0.70, sub_y=0.30)

    # Wellbeing Index transparency bar at bottom
    wb = FancyBboxPatch(
        (0.12, 0.14), 7.09, 0.92,
        boxstyle="round,pad=0.02,rounding_size=0.09",
        facecolor=P["teal_soft"], edgecolor=P["teal"], linewidth=1.3, zorder=2
    )
    ax.add_patch(wb)
    ax.text(0.32, 0.84, "WELLBEING INDEX  (Indicateur transparent de charge opérationnelle)",
            ha="left", va="center", fontsize=8.8, fontweight="bold", color=P["teal"], zorder=3)
    pills = [
        ("Actions en attente", P["indigo"]),
        ("Urgence", P["coral"]),
        ("Importance", P["amber"]),
        ("Pression échéances", P["teal_dark"]),
    ]
    pill_w = 1.56
    pill_gap = 0.15
    for idx, (plbl, pcol) in enumerate(pills):
        px = 0.30 + idx * (pill_w + pill_gap)
        pbox = FancyBboxPatch(
            (px, 0.25), pill_w, 0.40,
            boxstyle="round,pad=0.02,rounding_size=0.07",
            facecolor=P["surface"], edgecolor=pcol, linewidth=1.2, zorder=3
        )
        ax.add_patch(pbox)
        ax.text(px + pill_w / 2, 0.45, plbl, ha="center", va="center",
                fontsize=8.2, fontweight="bold", color=pcol, zorder=4)

    # Arrows
    _arrow(ax, 2.95, 3.90, 1.81, 3.56, color=P["teal"])
    _arrow(ax, 4.38, 3.90, 5.52, 3.56, color=P["amber"])
    _arrow(ax, 5.52, 2.46, 5.52, 2.22, color=P["amber"])
    _arrow(ax, 1.81, 2.46, 1.81, 2.22, color=P["muted"])
    _arrow(ax, 3.81, 1.76, 3.52, 1.76, color=P["teal"])

    out = FIGS / "hitl_decision_flow.png"
    fig.savefig(out, dpi=240)
    plt.close(fig)
    print(f"[fig] {out}")
    return out


ALL = [fig_architecture_pipeline, fig_hitl_decision_flow]

if __name__ == "__main__":
    for fn in ALL:
        fn()
