---
layout: figure
image: assets/live_n8n_pipeline.png
caption: "Production live (n8n.kpihx-labs.com, ~250 ms) : WhatsApp & Gmail -> Normalisation -> Annuaires -> NVIDIA NIM -> HITL -> MongoDB."
---

# Architecture data : pipeline n8n 11 nœuds et contrat strict

## Notes

Côté technique, l'objectif est une architecture sobre, auditable et sans sur-ingénierie.

1. Ingestion : WhatsApp (pont Baileys multi-session) et Gmail (poller OAuth2 12 s) poussent vers le pipeline n8n.
2. Normalisation et enrichissement déterministe : schéma canonique unique + jointure sur les annuaires MongoDB avant d'appeler l'IA.
3. Inférence ciblée : NVIDIA NIM renvoie un JSON strict (urgence, résumé, calendar_patch) sécurisé par un fallback déterministe FR/EN.
4. Stockage simple : MongoDB uniquement, zéro base vectorielle inutile, API FastAPI consommée par le frontend React/TypeScript.
