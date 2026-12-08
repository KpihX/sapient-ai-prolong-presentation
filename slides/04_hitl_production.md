---
layout: split
image: assets/live_hitl_modal.png
caption: "Capture réelle (sapient-ai.kpihx-labs.com) : carte de validation HITL générée par le contrat assist.calendar_patch avant écriture agenda."
---

# Fiabilité, Human-in-the-Loop et passage en production

> Éliminer l'ambiguïté entre IA et interface, puis industrialiser la stack pour des tests réels.

- **Contrat assist.calendar_patch**
  - Champs typés (date, horaire, titre), zéro regex côté UI.
- **Validation humaine stricte (HITL)**
  - Informationnel : synthèse ; impact planning : confirmation requise.
- **Gouvernance multi-tenant & reset** : JWT/RBAC, QR WhatsApp et OAuth Google par profil.
- **Stack industrialisée (Docker + CI/CD)**
  - n8n, MongoDB, bridge WhatsApp, API NVIDIA NIM et UI conteneurisés.

## Notes

Cette dernière slide résume ce qui transforme un prototype de hackathon en outil fiable en production : le contrat de décision et l'industrialisation.

Premier point : la frontière entre l'IA et l'interface. Dans beaucoup de prototypes, le frontend essaie de deviner à partir d'un texte libre s'il faut modifier un agenda. Ici, le backend émet un contrat explicite assist.calendar_patch avec des champs strictement typés : un booléen should_render, le type de patch, la date, les horaires, le lieu et le titre. Le frontend reste donc entièrement déterministe.

Deuxième point : la règle Human-in-the-Loop. Si un message est purement informationnel, il est résumé et classé dans l'Inbox. S'il impacte l'emploi du temps, le pipeline ne modifie jamais l'agenda tout seul : il ouvre la carte de validation visible à droite, et la confirmation explicite de l'utilisateur ajoute réellement le créneau dans son Google Calendar et sur Home/Calendar.

Enfin, j'ai poursuivi le projet au-delà du hackathon en industrialisant toute la stack : authentification JWT avec rôles (admin, teacher, student), isolation par utilisateur, QR code WhatsApp multi-session et OAuth2 Google (Gmail + Calendar) individuels dans Settings, conteneurisation Docker Compose (n8n, MongoDB, bridge Baileys, API NVIDIA NIM, frontend React) et pipeline CI/CD GitLab, sans sur-ingénierie ni base vectorielle superflue. C'est exactement cette démarche que je souhaite apporter chez Prolong : livrer vite pour valider la valeur métier, puis verrouiller les contrats de données et l'infrastructure pour que l'automatisation tienne en production. Je suis ravi de répondre à vos questions.
