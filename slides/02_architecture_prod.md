---
layout: top_image_cards
image: build/figs/architecture_pipeline.png
---

# Architecture & Production : 4 couches industrialisées

## Contrat strict {teal}
JSON calendar_patch typé (date, horaire, salle), zéro regex côté UI.

## Validation HITL {amber}
Zéro écriture agenda automatique : confirmation 1 clic avant Google Calendar.

## Multi-tenant natif {indigo}
Auth JWT/RBAC, session WhatsApp QR et Google OAuth2 isolés par profil.

## Stack industrialisée {blue}
Docker, Traefik, MongoDB (zéro vector DB), GitLab CI/CD et 59 tests.

## Notes

Voici le cœur technique derrière la démo que vous venez de voir.

En haut, le pipeline réel en production sur n8n (11 nœuds, ~250 ms) : les webhooks WhatsApp et Gmail sont normalisés dans un schéma unique, enrichis par les annuaires MongoDB, puis classifiés par NVIDIA NIM (avec fallback déterministe FR/EN) avant le branchement HITL et la persistance MongoDB.

En bas, les quatre garanties de production : contrat strict calendar_patch typé, validation humaine systématique (vue dans la démo), isolation multi-tenant complète (JWT, QR WhatsApp, OAuth2 Google par compte), et stack conteneurisée sans base vectorielle superflue, validée par 59 tests automatisés.
