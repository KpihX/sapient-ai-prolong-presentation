---
layout: figure
figure: cashflow_24m
caption: "Trésorerie cumulée sur 24 mois (290 €/mois/école) : l'Inférence API limite les fonds propres à ~13 k€ (équilibre M15), tandis que le Souverain Mac Mini demande ~30 k€ de capital matériel."
---

# Cash-Flow sur 24 mois : Inférence API vs Souverain Local

## Notes

Cette courbe compare simplement l'impact trésorerie sur 24 mois des deux vrais régimes de production (modèle Python dans scripts/figures/economics.py) :

- Inférence API (DeepSeek V4.1 Flash / Mistral, courbe cyan) : un modèle rapide et économique suffit largement pour l'extraction structurée. Avec des coûts fixes bas et un coût variable de 0,41 €/user, le besoin en fonds propres reste contenu à ~13 k€ (équilibre M15, +43 k€ à M24) et peut descendre à ~8 k€ avec un paiement annuel d'avance.
- Souverain Local (Mac Mini M4 Pro, courbe ambre) : achats matériels par paliers de 112 utilisateurs (coûts fixes élevés, variable minimal 0,11 €/user) -> creux de trésorerie à -29,5 k€, pertinent surtout en option premium financée sur site par l'établissement.
