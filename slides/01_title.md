---
layout: title
kicker: "PROJET DATA & AUTOMATISATION  |  IPAI FOUNDATION HACKATHON (HEILBRONN)"
footer: "Ivann KAMDEM POUOKAM (École Polytechnique, X24)  |  Entretien Prolong  |  Décembre 2026"
---

# Sapient-AI : unifier le bruit opérationnel en actions fiables

> Couche légère d'automatisation multi-canal et de décision assistée par IA, avec validation humaine stricte.

## 3e prix / 10 {teal}
Équipes internationales sélectionnées (suite HI! PARIS -> IPAI Heilbronn)

## 3 canaux -> 1 {indigo}
Mail, WhatsApp et calendrier unifiés dans un flux structuré unique

## 100 % HITL {amber}
Aucune mutation d'agenda sans validation explicite de l'utilisateur

## Notes

Bonjour Henri, merci pour cet échange. Pour répondre à votre demande, je vais présenter en moins de dix minutes un projet Data et Automatisation que nous avons conçu et livré lors de l'IPAI Foundation Hackathon à Heilbronn, où notre équipe a terminé troisième sur dix équipes internationales sélectionnées à la suite du hackathon HI! PARIS.

Le projet s'appelle Sapient-AI. Le problème de départ est très concret et proche des enjeux d'opérations chez Prolong : des informations critiques arrivent en continu sur des canaux hétérogènes et non structurés (e-mails, WhatsApp, alertes scolaires), et une personne déjà surchargée doit tout lire, croiser avec ses annuaires, prioriser et mettre à jour son planning à la main.

Notre réponse a été de construire une couche légère d'automatisation data : elle ingère et normalise ces flux en temps réel, les enrichit via des référentiels structurés, utilise un modèle de langage uniquement là où il apporte de la valeur (classification, synthèse, extraction de patch), et garantit un contrôle humain strict avant toute modification critique. Je vais couvrir d'abord l'angle métier et le parallèle avec Prolong, puis l'architecture technique de bout en bout, et enfin le contrat de gouvernance et la mise en production.
