---
layout: figure
image: assets/live_n8n_pipeline.png
caption: "Capture réelle en production (n8n.kpihx-labs.com, 461 ms) : Webhooks WA/Email -> Normalisation -> Annuaires -> LLM NVIDIA NIM -> IF HITL -> MongoDB."
---

# Architecture technique : pipeline data n8n-first et contrat d'API strict

> Séparation nette entre orchestration d'ingestion, inférence structurée, persistance documentaire et présentation.

## Notes

Passons à l'architecture technique. Nous avons conçu le backend autour d'un principe simple : garder l'orchestration lisible et auditable avec n8n, tout en imposant des contrats de données stricts entre chaque étape et en évitant toute sur-ingénierie.

À gauche, les flux entrants arrivent depuis trois sources : WhatsApp via un pont Baileys, les e-mails, et un jeu de données de démonstration pour rejouer des scénarios de bout en bout. Chaque source passe par un noeud de normalisation dédié dans n8n qui produit un format canonique unique, quelle que soit l'origine du message.

Au centre, le pipeline enrichit d'abord l'événement de manière déterministe en croisant deux référentiels MongoDB (staff_directory et family_directory), puis applique un pré-classement par règles. Cela évite d'envoyer du bruit brut au modèle de langage et ancre le contexte métier avant l'inférence. Le LLM (NVIDIA NIM) n'intervient ensuite que pour générer un JSON strictement typé : résumé, niveau d'urgence, catégorie, action requise, et surtout un objet explicite calendar_patch lorsqu'un créneau est impacté. Un noeud Parse Classified Event valide cette sortie et route les impacts agenda vers la branche HITL avant écriture.

À droite, les événements structurés sont persistés directement dans MongoDB (school_events), sans base vectorielle inutile pour rester léger et rapide. Enfin, l'interface React/TypeScript consomme quatre routes REST explicites (brief, feed, event et action), avec une séparation stricte entre les workflows publiés et le reset de démo.
