---
layout: figure
figure: unit_economics_scaling
annexe: true
caption: "Hypothèses : 550 évts/user/mois (650 tok in, 130 tok out), pic 0,125 req/min/user (η = 0,7) -> Free max 224 users, API 0,41 €/user, Mac Mini M4 Pro 112 users/nœud (73 €/mois)."
---

# Annexe A1 : Unit Economics, Scaling N utilisateurs & Élasticité

## Notes

Modèle mathématique complet codé dans scripts/figures/economics.py :
- Charge mesurée : 25 msg/j × 22 j = 550 évts/user/mois ; pic matinal 30 % en 1 h -> λ_pic = 0,125 req/min/user ; 357,5k tokens in + 71,5k tokens out / user / mois.
- Free Tier (40 RPM) : N_max = floor(0,7 × 40 / 0,125) = 224 users max (PoC uniquement, zéro SLA).
- API payante (modèle 8-9B) : 0,061 € LLM + 0,35 € infra/Baileys = 0,41 €/user/mois (+ 120 € fixe).
- Local souverain (Mac Mini M4 Pro 48 Go, 2 200 € amortis 36 mois + 12 € élec = 73 €/mois/nœud) : ~50 tok/s -> 20 RPM/nœud -> 112 users/nœud, coût en marches d'escalier K(N) = ceil(N/112). Plus cher que l'API en coût pur, mais vendable en option RGPD on-premise (+150 €/mois).
- Demande B2B logistique : prix optimal 290 €/mois/école en zone inélastique (|ε_p| ≈ 0,55 < 1), avant le seuil budgétaire d'appel d'offres (~400 €/mois).
