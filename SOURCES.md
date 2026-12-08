# Sources & Fact Verification

Every claim in this 4-slide deck is traced to a primary artifact in the cloned Sapient.AI repositories (`~/Labs/Pro/IPAI_HI-Paris/`):

| Claim | Source file |
|---|---|
| 3rd prize out of 10 international teams, 50h hackathon in Heilbronn (IPAI Foundation, selected from HI! PARIS) | `~/Labs/KpihX-Labs/cv/CV_KAMDEM_Ivann.pdf` |
| Product positioning "lightweight by design", 4 frontend screens (`Home`, `Inbox`, `Tasks`, `Calendar`) | `insight/frontend/README.md`, `insight-presentation/submission/TECHNICAL_SOLUTION_SUBMISSION.md` |
| Multi-channel ingestion: Email (IMAP), WhatsApp (`wa-bridge.js` via Baileys), Portals/Webhooks | `insight/backend/README.md`, `insight/backend/n8n/architecture.md` |
| Pipeline stages: `normalize-*` -> `staff_directory` + `family_directory` -> `pre-classify` -> LLM -> `Parse Classified Event` -> MongoDB (`school_events`) + Qdrant | `insight/backend/n8n/architecture.md` |
| Published REST API: `GET /dashboard/brief`, `GET /dashboard/feed`, `GET /dashboard/event`, `POST /dashboard/action` | `insight/backend/n8n/api.md` |
| Explicit contract `assist.calendar_patch` (`should_render`, `patch_type`, `date`, `start_time`, `end_time`, `title`) | `insight/backend/n8n/api.md`, `insight/frontend/README.md` |
| Wellbeing Index signals: pending action-required items, urgency, importance, deadline pressure | `insight-presentation/submission/TECHNICAL_SOLUTION_SUBMISSION.md` (§6) |
| Published vs manual workflow split (`Read API`, `Action API` vs `Ingestion`, `Demo Seed`, `Demo Reset`) | `insight/backend/README.md` |
