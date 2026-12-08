# Rules that bind - Sapient.AI presentation for Prolong

Quoted from Henri Bouxin's email (2026-12-01, Co-Founder, Head of Operations & Data at Prolong) and `k-presentation`:

1. **3 to 4 slides maximum** ("je te propose de preparer 3-4 slides max pour me presenter un projet data").
   - Honoured: exactly 4 slides (`01_title.md` to `04_hitl_production.md`).
2. **Both business and technical dimensions** ("tant la partie business que la partie technique").
   - Honoured: Slide 1 (executive hook + KPIs), Slide 2 (business problem, positioning, operational impact & Prolong parallel), Slide 3 (end-to-end data/orchestration architecture), Slide 4 (HITL reliability, contract, Wellbeing Index & productionization).
3. **20 minutes total slot** ("20 min de l'entretien sur ton projet data et mes questions eventuelles").
   - Honoured: ~8-10 minutes spoken walkthrough leaving 10-12 minutes for deep technical and business Q&A.
4. **Zero hallucination / every fact verified** (`SOURCES.md`):
   - Every route, component, workflow name, and award comes directly from `KpihX/insight` and `KpihX/insight-presentation`.
5. **No "Merci / Questions" closing slide** (`k-presentation` rule):
   - Slide 4 ends on concrete productionization and live demo readiness.
6. **ASCII hyphens only** (no em-dash, en-dash, triple dash in prose, spaced double dash, or tilde):
   - Enforced by `scripts/check-dashes.sh` as first step of `make build` and `make check`.
