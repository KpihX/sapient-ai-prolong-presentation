---
layout: figure
figure: architecture_pipeline
annexe: true
caption: "Architecture fonctionnelle 4 couches : Ingestion (Gmail OAuth2, Baileys, Calendar) -> n8n & NVIDIA NIM -> MongoDB + FastAPI -> UI React + HITL."
---

# Annexe A2 : Architecture fonctionnelle 4 couches

## Notes

Vue d'architecture détaillée en 4 couches pour répondre aux questions techniques approfondies : séparation nette entre les sources externes, l'orchestration n8n, la persistance MongoDB + API FastAPI (sans base vectorielle), et la surface React + HITL.
