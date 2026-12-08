---
layout: columns
outcome: "Parallèle Prolong Ops : capter des flux externes hétérogènes à coût marginal faible, garder un humain en validation."
---

# Business & Modèles : coûts, prix et arbitrages

## 1. Coûts & Pricing {teal}

- Prix : 290 €/mois/école (~5 €/user, ROI > 40x).
- Demande peu sensible sous 350 € (|ε_p| ≈ 0,56).
- Marge brute > 90 % ; point mort à 11 écoles.

## 2. Les 3 modèles d'infra {indigo}

- **Gratuit** : plafonné à ~224 users (pilote seul).
- **Cloud API** : fixes bas, variable 0,41 €/user.
- **Souverain local** : fixes élevés (Mac Mini), variable 0,11 €.

## 3. SWOT synthétique {amber}

- **S** : onboarding 2 min, HITL, 0 migration d'outil.
- **W** : dépendance WhatsApp Baileys non officiel.
- **O** : option souveraine sur site (données élèves).
- **T** : ENT historiques et limites API gratuites.

## Notes

Côté business, j'ai modélisé trois régimes réalistes sans naïveté sur les offres gratuites (formules détaillées en Annexe A1).

1. Pricing et demande : à 290 €/mois par établissement (~5 €/enseignant), on reste sous le seuil d'appel d'offres dans la zone peu sensible au prix (|ε_p| ≈ 0,56 < 1), avec un ROI temps libéré supérieur à 40x pour l'école et une marge brute supérieure à 90 %.
2. Comparaison des 3 modèles : le modèle gratuit plafonne à ~224 utilisateurs (4 écoles) ; le modèle Cloud API payant combine coûts fixes bas et coût variable faible (0,41 €/user/mois) ; le modèle souverain local (Mac Mini M4 Pro) impose des coûts fixes matériels plus élevés (2 200 € par palier de 112 users) pour un coût variable quasi nul (0,11 €/user) et des données 100 % sur site.
3. SWOT honnête : adoption rapide et contrôle humain, faiblesse assumée sur Baileys, opportunité souveraine RGPD, menace des ENT historiques.
