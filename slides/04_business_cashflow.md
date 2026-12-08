---
layout: figure
figure: cashflow_24m
caption: "Trésorerie cumulée sur 24 mois (290 €/mois/école) : le Cloud API minimise le besoin en fonds propres (~8-13 k€), le Souverain Mac Mini exige plus de capital matériel, le Gratuit bloque à 4 écoles."
---

# Trajectoire de Cash-Flow sur 24 mois : les 3 modèles comparés

## Notes

Cette courbe de Cash-Flow cumulée compare directement l'impact trésorerie des trois modèles sur 24 mois (modèle Python dans scripts/figures/economics.py).

- Modèle Gratuit (courbe rouge) : plafonné à ~224 utilisateurs (4 écoles), la croissance s'arrête et la trésorerie se dégrade continuellement.
- Modèle Cloud API (courbes cyan et vert) : coûts fixes bas, coût variable faible (0,41 €/user). Le besoin en capitaux propres reste contenu à ~13 k€ en paiement mensuel (retour à l'équilibre M15), et tombe à ~8 k€ avec un paiement annuel encaissé d'avance (trésorerie positive dès M4).
- Modèle Souverain Local sur Mac Mini M4 Pro (courbe ambre) : achats matériels par paliers de 112 utilisateurs (coûts fixes élevés, coût variable minimal 0,11 €/user) -> creux de trésorerie plus profond, pertinent en option premium sur site financée par l'établissement.
