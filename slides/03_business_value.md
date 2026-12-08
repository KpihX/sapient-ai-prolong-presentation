---
layout: columns
outcome: "Parallèle Prolong Ops : capter des flux externes hétérogènes à coût marginal faible, garder un humain en validation."
---

# Business & Unit Economics : modèle rentable et lisible

## 1. Coûts & Pricing {teal}

- Fixes : 120 €/mois infra (+ équipe lean 2,75 k€).
- Variables : 0,41 €/user/mois (API 9B + Baileys).
- Prix : 290 €/mois/école (~5 €/user, |ε_p| < 1).

## 2. Finance & Scaling {indigo}

- Free tier : plafonné à ~224 users (sans SLA).
- Marge brute 92 % ; point mort M7 (11 écoles).
- Besoin fonds propres : 8 à 13 k€ (BFR annuel < 0).

## 3. SWOT synthétique {amber}

- **S** : onboarding 2 min, HITL, 0 migration d'outil.
- **W** : dépendance WhatsApp Baileys non officiel.
- **O** : option On-Premise RGPD (Mac Mini M4 Pro).
- **T** : ENT historiques et limites API gratuites.

## Notes

Côté business, j'ai modélisé l'économie réelle du projet sans naïveté sur les tiers gratuits (formules de scaling et élasticité détaillées en Annexe A1).

1. Structure de coûts et pricing : le free tier NVIDIA NIM plafonne à 224 utilisateurs (40 RPM sans SLA), donc en production on passe sur API payante légère (0,06 € de tokens + 0,35 € d'infra = 0,41 € variable/user/mois, pour 120 €/mois d'infra fixe). À 290 €/mois par établissement (~5 €/enseignant), on reste sous le seuil d'appel d'offres dans la zone inélastique de la demande (|ε_p| ≈ 0,56 < 1), avec un ROI temps libéré supérieur à 40x pour l'école.
2. Finance : marge brute 92 %, point mort opérationnel à 11 écoles (M7), besoin en fonds propres réduit à 8-13 k€.
3. SWOT honnête : force d'adoption immédiate et HITL, faiblesse assumée sur Baileys (à migrer vers WhatsApp Cloud API à grande échelle), opportunité souveraine on-premise RGPD (Mac Mini M4 Pro), menace des ENT en place.
