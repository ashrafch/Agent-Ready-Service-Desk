# Architecture — Agent-Ready Service Portal

## Architettura logica

```text
Human Web UI
React + Mantine
        |
        | REST API
        v
Backend API
FastAPI
        |
        | Services
        v
Domain Services
CustomerService, InterventionService, ReportService, AgentService, AuditService
        |
        | ORM
        v
Database
SQLite dev / PostgreSQL prod
```

## Layer principali

### 1. Human UI

Interfaccia web usata da tecnici e responsabili service.

Pagine:

- Dashboard;
- Customers;
- Machines;
- Interventions;
- Approvals;
- Agent Layer Debug.

### 2. Backend API

Espone endpoint REST per UI umana e agent layer.

Gruppi route:

- `/customers`
- `/machines`
- `/interventions`
- `/approvals`
- `/agent`
- `/health`

### 3. Domain Services

Tutta la logica non banale deve stare in `services/`, non direttamente nelle route.

Servizi minimi:

- `ReportService`: genera report da note grezze;
- `AgentService`: valida azioni agentiche e produce manifest/state/actions;
- `AuditService`: registra eventi;
- `ApprovalService`: crea e gestisce richieste di approvazione.

### 4. Agent Action Layer

Layer che rende il sistema usabile da agenti AI.

Deve fornire:

- manifest delle capacità;
- stato operativo sintetico;
- lista azioni disponibili;
- schema input/output azioni;
- richiesta approvazione per azioni sensibili;
- audit log.

### 5. Governance Layer

Per MVP è semplice ma deve esistere:

- approval request;
- risk level;
- audit log;
- blocco azioni high-risk senza approvazione.

## Decisioni tecniche

### Backend

Preferire una struttura modulare semplice:

```text
backend/app/
  main.py
  config.py
  database.py
  models.py
  schemas.py
  routes/
  services/
```

Evitare una clean architecture troppo pesante all'inizio.

### Database

Usare SQLite per sviluppo locale. La configurazione deve leggere `DATABASE_URL` per passare facilmente a PostgreSQL.

### Frontend

Usare React + Vite + TypeScript + Mantine. Evitare stato globale complesso. Usare TanStack Query per chiamate API.

### AI Provider

Non chiamare direttamente provider AI nelle route. Usare interfaccia servizio:

```python
class ReportService:
    def generate_report(self, raw_notes: str) -> str:
        ...
```

In futuro sarà possibile creare:

- `DeterministicReportService`
- `OpenAIReportService`
- `AnthropicReportService`

## Principi agent-ready

Ogni azione agentica deve avere:

- id stabile;
- descrizione chiara;
- schema input;
- schema output;
- risk level;
- flag `requires_approval`;
- audit log.

## Error handling

Usare errori HTTP chiari:

- 404 per entità non trovate;
- 400 per input non valido lato dominio;
- 422 per validazione Pydantic;
- 409 per conflitti;
- 500 solo per errori inattesi.

## Testing consigliato

MVP:

- test manuali via `/docs` FastAPI;
- test frontend manuale;
- in futuro pytest per backend;
- in futuro Playwright per flussi UI.
