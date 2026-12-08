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
- **Gouvernance & reset démo** : actions handled / archive tracées, remise à zéro propre.
- **Stack industrialisée (Docker + CI/CD)**
  - n8n, MongoDB, bridge WhatsApp, API et UI conteneurisés.

## Notes

Cette dernière slide résume ce qui transforme un prototype de hackathon en outil fiable en production : le contrat de décision et l'industrialisation.

Premier point : la frontière entre l'IA et l'interface. Dans beaucoup de prototypes, le frontend essaie de deviner à partir d'un texte libre s'il faut modifier un agenda. Ici, le backend émet un contrat explicite assist.calendar_patch avec des champs strictement typés : un booléen should_render, le type de patch, la date, les horaires et le titre. Le frontend reste donc entièrement déterministe.

Deuxième point : la règle Human-in-the-Loop visible sur le schéma à droite. Si un message est purement informationnel (Scénario A), il est résumé, classé dans l'Inbox et l'utilisateur peut le marquer comme traité en un clic. S'il impacte l'emploi du temps (Scénario B), le pipeline ne modifie jamais le calendrier tout seul : il ouvre une carte de validation présentant le créneau exact, et c'est la confirmation explicite de l'utilisateur qui applique le patch en overlay sur Home et Calendar.

Enfin, j'ai poursuivi le projet au-delà du hackathon en industrialisant toute la stack : conteneurisation Docker Compose multi-services (n8n, MongoDB, pont WhatsApp Baileys, API NVIDIA NIM et frontend React), pipeline CI/CD GitLab et reset de démo propre, sans sur-ingénierie ni base vectorielle superflue. C'est exactement cette démarche que je souhaite apporter chez Prolong : livrer vite pour valider la valeur métier, puis verrouiller les contrats de données et l'infrastructure pour que l'automatisation tienne en production. Je suis ravi de répondre à vos questions.
