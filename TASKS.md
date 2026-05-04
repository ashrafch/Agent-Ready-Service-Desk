# Tasks — Roadmap di sviluppo

Procedere in ordine. Ogni task deve lasciare il progetto avviabile.

## Phase 0 — Repo setup

- [x] Creare struttura cartelle `backend/` e `frontend/`.
- [x] Aggiungere `.gitignore` per Python, Node, env, database locali.
- [x] Aggiungere README con comandi di avvio.

## Phase 1 — Backend foundation

- [x] Creare app FastAPI.
- [x] Aggiungere `GET /health`.
- [x] Configurare database SQLite tramite `DATABASE_URL`.
- [x] Definire modelli base: Customer, Machine, Intervention, ApprovalRequest, AuditLog.
- [x] Creare tabelle all'avvio in dev.

## Phase 2 — Customer API

- [x] `POST /customers`
- [x] `GET /customers`
- [x] `GET /customers/{id}`
- [x] `PUT /customers/{id}`
- [x] `DELETE /customers/{id}` soft o hard semplice per MVP.
- [x] Calcolare ore residue: total - used.

## Phase 3 — Machine API

- [x] `POST /machines`
- [x] `GET /machines`
- [x] `GET /machines/{id}`
- [x] `GET /customers/{id}/machines`
- [x] `PUT /machines/{id}`
- [x] `DELETE /machines/{id}`.

## Phase 4 — Intervention API

- [x] `POST /interventions`
- [x] `GET /interventions`
- [x] `GET /interventions/{id}`
- [x] `GET /customers/{id}/interventions`
- [x] `PUT /interventions/{id}`
- [x] `POST /interventions/{id}/generate-report`
- [x] Aggiornare ore usate cliente solo dopo flusso controllato.

## Phase 5 — Report service

- [x] Creare `ReportService` deterministico.
- [x] Input: raw_notes.
- [x] Output: report professionale.
- [x] Isolare il servizio per futura integrazione LLM.

## Phase 6 — Approval center

- [x] Creare approval request.
- [x] `GET /approvals`
- [x] `POST /approvals/{id}/approve`
- [x] `POST /approvals/{id}/reject`
- [x] Salvare reviewer e timestamp.
- [x] Audit log per approve/reject.

## Phase 7 — Agent layer

- [x] `GET /agent/manifest`
- [x] `GET /agent/state`
- [x] `GET /agent/actions`
- [x] `POST /agent/actions/create_intervention_draft`
- [x] `POST /agent/actions/generate_report`
- [x] `POST /agent/actions/prepare_customer_email`
- [x] Audit log per ogni azione agentica.
- [x] Approval obbligatoria per azioni high-risk.

## Phase 8 — Frontend foundation

- [x] Creare frontend Vite React TypeScript.
- [x] Installare Mantine.
- [x] Creare layout con sidebar.
- [x] Configurare API client.
- [x] Pagine vuote: Dashboard, Customers, Machines, Interventions, Approvals, Agent.

## Phase 9 — Frontend CRUD basic

- [x] Lista clienti.
- [x] Form creazione cliente.
- [x] Lista macchine.
- [x] Form creazione macchina.
- [x] Lista interventi.
- [x] Form creazione intervento.
- [x] Bottone genera report.

## Phase 10 — Frontend agent/governance

- [x] Pagina approvals con approva/rifiuta.
- [x] Pagina Agent che mostra manifest/state/actions.
- [x] Form test per creare bozza intervento da agent action.

## Phase 11 — Polish MVP

- [x] Gestione loading/error UI.
- [x] Seed dati demo.
- [x] README aggiornato.
- [x] Smoke test manuale documentato.

## Priorità assoluta

1. Backend funzionante.
2. Modelli dati corretti.
3. Agent contract rispettato.
4. Approval e audit presenti.
5. Frontend semplice ma usabile.
