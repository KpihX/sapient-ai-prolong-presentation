---
layout: split
image: assets/live_hitl_modal.png
caption: "Modale HITL en production (sapient-ai.kpihx-labs.com) : validation 1 clic avant écriture Google Calendar."
---

# Fiabilité HITL et industrialisation en production

- **Contrat strict calendar_patch** : date, horaire et lieu typés.
- **Validation humaine (HITL)** : zéro écriture agenda automatique.
- **Multi-tenant natif** : JWT/RBAC, QR WhatsApp et OAuth2 par profil.
- **Stack industrialisée** : Docker, Traefik, GitLab CI/CD, 59 tests.

## Notes

Ce qui fait passer le projet du prototype hackathon à la production, c'est la discipline sur les contrats et le déploiement :

- Le backend émet un contrat typé assist.calendar_patch : l'interface ne devine jamais rien par regex.
- Aucune mutation d'agenda n'a lieu sans clic humain, puis l'événement est écrit en réel dans Google Calendar.
- Chaque utilisateur dispose de son espace isolé (JWT/RBAC, session WhatsApp privée, compte Google OAuth2).
- L'ensemble est conteneurisé (Docker Compose + Traefik + Cloudflare Tunnel) et déployé en continu via GitLab CI/CD avec 59 tests automatisés. Je suis prêt pour vos questions.
