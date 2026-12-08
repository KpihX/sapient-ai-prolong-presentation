---
layout: figure
figure: unit_economics_scaling
annexe: true
caption: "Hypothèses : 550 évts/user/mois (650 tok in, 130 tok out), pic 0,125 req/min/user (η = 0,7) -> Gratuit max 224 users, Cloud API 0,41 €/user, Mac Mini M4 Pro 112 users/nœud (73 €/mois)."
---

# Annexe A1 : Coûts selon N utilisateurs & Élasticité-prix

## Notes

Modèle mathématique complet codé dans scripts/figures/economics.py :
- Charge mesurée : 25 msg/j x 22 j = 550 évts/user/mois ; pic matinal 30 % en 1 h -> 0,125 req/min/user ; 357,5k tokens in + 71,5k tokens out / user / mois.
- Gratuit (40 req/min) : plafonné à 224 utilisateurs max (pilote uniquement, sans garantie de service).
- Cloud API payante (modèle 8-9B) : 0,061 € IA + 0,35 € infra = 0,41 €/user/mois (+ 120 € fixe).
- Souverain local (Mac Mini M4 Pro 48 Go, 2 200 € amortis 36 mois + 12 € élec = 73 €/mois/nœud) : 112 users/nœud, coût en marches d'escalier K(N) = ceil(N/112). Plus cher que l'API en coût pur, mais différenciateur fort sur la souveraineté des données.
- Demande B2B Éducation : prix optimal 290 €/mois/école en zone peu sensible au prix (|ε_p| ≈ 0,56 < 1), avant le seuil d'appel d'offres (~400 €/mois).
