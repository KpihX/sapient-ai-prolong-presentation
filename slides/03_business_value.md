---
layout: columns
outcome: "Parallèle Prolong Ops : capter des flux externes hétérogènes à coût marginal faible, garder un humain en validation."
---

# Business : Modèle économique & SWOT

## 1. Modèle économique {teal}

- **Pricing** : 290 €/mois/école (~5 €/user, ROI > 40x, |ε_p| ≈ 0,56).
- **Cas 1 Souverain** (Mac Mini) : fixes élevés (2 200 €/112 users), variable 0,11 €.
- **Cas 2 API** (DeepSeek V4.1 Flash / Mistral) : fixes 120 €, variable 0,41 €.
- **Point mort** : 11 écoles (marge > 90 % ; gratuit plafonné à 4 écoles).

## 2. SWOT synthétique {amber}

- **Forces** : onboarding 2 min, contrôle humain (HITL), zéro migration d'outil.
- **Faiblesses** : dépendance WhatsApp (Baileys non officiel), capital matériel si souverain.
- **Opportunités** : offre souveraine sur site (données élèves) et paiement annuel d'avance.
- **Menaces** : ENT historiques (Pronote / ÉcoleDirecte) et évolution des tarifs API.

## Notes

Côté business, les coûts, le pricing et l'architecture d'inférence sont directement liés (modèle complet dans scripts/figures/economics.py).

1. Modèle économique : à 290 €/mois par établissement (~5 €/enseignant), on reste sous le seuil d'appel d'offres dans une zone peu sensible au prix (|ε_p| ≈ 0,56 < 1), avec un ROI supérieur à 40x et un point mort à 11 écoles. Pour l'extraction JSON visée, deux régimes réalistes existent (le gratuit plafonnant à ~224 users / 4 écoles pour un pilote) :
   - Cas 1 Souverain local (Mac Mini M4 Pro) : coûts fixes matériels élevés (2 200 € par palier de 112 users), coût variable minimal (0,11 €/user) et données 100 % sur site.
   - Cas 2 Inférence API (DeepSeek V4.1 Flash ou Mistral) : un modèle léger suffit largement ; coûts fixes bas (120 €/mois), variable 0,41 €/user, marge brute > 90 %.
2. SWOT synthétique : adoption rapide et garde-fou humain en forces, dépendance Baileys et capital matériel assumés en faiblesses, différenciation souveraine en opportunité, ENT historiques et tarifs API en menaces.
