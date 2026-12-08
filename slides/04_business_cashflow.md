---
layout: figure
figure: cashflow_24m
caption: "Simulation 24 mois (2 pilotes M1-M2 -> 51 écoles M24, ARR 177 k€) : point mort M7 (11 écoles), creux trésorerie -8 k€ (annuel, BFR < 0) vs -12,6 k€ (mensuel)."
---

# Trajectoire financière : Cash-Flow 24 mois, BFR & Capitaux propres

## Notes

Cette slide présente la trajectoire financière réaliste sur 24 mois (modélisée dans scripts/figures/economics.py).

À gauche, la montée en MRR face à la structure de coûts fixes (2 750 €/mois M1-M12 puis 5 750 €/mois M13-M24 avec recrutement Ops/Sales) et variables (22,6 €/école/mois) : le point mort opérationnel est atteint dès M7 avec 11 établissements payants (3,2 k€ MRR).

À droite, l'impact concret du BFR sur le besoin en capitaux propres : en facturation mensuelle, le creux de trésorerie atteint -12,6 k€ (payback M15) ; en facturation annuelle (3 200 €/an encaissés d'avance), le BFR devient négatif, limitant le besoin en fonds propres à ~8 k€ avec un retour à l'équilibre trésorerie dès M4. Je suis prêt pour vos questions, avec deux annexes disponibles sur le scaling N utilisateurs et l'architecture détaillée.
