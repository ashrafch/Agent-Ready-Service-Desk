# Agent-Ready Service Portal

Portale B2B per reparti di assistenza tecnica industriale, progettato per essere usato sia da operatori umani sia da agenti AI in modo controllato, tracciabile e sicuro.

Il prodotto gestisce clienti, macchine installate, interventi tecnici, pacchetti ore, report e azioni assistite da AI. Il focus non è creare un semplice chatbot, ma costruire una piattaforma operativa con un `Agent Action Layer`: un insieme di endpoint, contratti dati, permessi e workflow che permettono a un agente AI di preparare, proporre ed eseguire azioni aziendali con approvazione umana quando necessario.

## Obiettivo MVP

Realizzare una prima versione funzionante con:

- backend FastAPI;
- database SQLite in sviluppo, predisposto per PostgreSQL;
- frontend React + Vite + Mantine UI;
- gestione clienti;
- gestione macchine;
- gestione interventi;
- pacchetti ore;
- generazione bozza report AI-ready;
- approval center per azioni sensibili;
- audit log;
- endpoint agentici: manifest, state, actions, execute.

## Stack

### Backend

- Python 3.11+
- FastAPI
- SQLModel o SQLAlchemy
- Pydantic
- SQLite per sviluppo locale
- PostgreSQL-ready tramite variabile `DATABASE_URL`
- Uvicorn

### Frontend

- React
- Vite
- TypeScript
- Mantine UI
- TanStack Query
- React Router

### AI / Agent Layer

Per l'MVP l'AI può essere simulata con servizi interni deterministici. L'integrazione LLM reale deve essere isolata dietro una service interface, per esempio `AIService`, così da poter collegare OpenAI, Anthropic o altri provider in futuro senza riscrivere la logica applicativa.

## Comandi attesi

### Docker Compose

Modo consigliato per avviare tutto in locale:

```bash
docker compose up --build
```

Servizi:

- frontend: `http://127.0.0.1:5173`
- backend API: `http://127.0.0.1:8000`
- backend docs: `http://127.0.0.1:8000/docs`

Il backend usa SQLite dentro un volume Docker persistente chiamato `backend-data`.

Comandi utili:

```bash
docker compose ps
docker compose logs -f backend
docker compose logs -f frontend
docker compose down
docker compose down -v  # rimuove anche il database demo persistente
```

Smoke test con Docker acceso:

```bash
curl http://127.0.0.1:8000/health
curl http://127.0.0.1:8000/agent/state
```

### Backend

```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

API disponibili:

- `GET /health`
- CRUD base: `/customers`, `/machines`, `/interventions`
- governance: `/approvals`, `/audit-logs`
- agent layer: `/agent/manifest`, `/agent/state`, `/agent/actions`, `/agent/actions/*`

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Il frontend usa `VITE_API_BASE_URL`, con default `http://127.0.0.1:8000`.

## Stato implementazione MVP

Questa fondazione iniziale include:

- backend FastAPI modulare con SQLModel e SQLite;
- seed dati demo automatico all'avvio;
- modelli Customer, Machine, Intervention, ApprovalRequest e AuditLog;
- generazione report deterministica isolata in `ReportService`;
- approval center e audit log per azioni importanti;
- agent action layer conforme al contratto MVP;
- frontend React/Vite/TypeScript con Mantine, React Router e TanStack Query;
- pagine Dashboard, Customers, Machines, Interventions, Approvals e Agent.

## Smoke test manuale

1. Avviare il backend e aprire `http://127.0.0.1:8000/docs`.
2. Verificare `GET /health`.
3. Aprire il frontend su `http://127.0.0.1:5173`.
4. Creare un cliente, una macchina e un intervento.
5. Generare un report da un intervento.
6. Aprire la pagina Agent e inviare `create_intervention_draft`.
7. Verificare che la richiesta appaia in Approvals e che approve/reject aggiorni lo stato.

## Documenti importanti

- `CODEX_PROMPT.md`: prompt operativo da dare a Codex.
- `PROJECT_SPEC.md`: specifica funzionale e tecnica sintetica.
- `ARCHITECTURE.md`: architettura target.
- `AGENT_CONTRACT.md`: contratto del layer agentico.
- `TASKS.md`: roadmap di sviluppo a step piccoli.
- `CODING_RULES.md`: regole di implementazione per mantenere il codice pulito.

## Principio guida

Ogni funzione deve essere utile anche senza AI. L'AI deve aumentare produttività e controllo, non diventare una dipendenza fragile. Le azioni sensibili devono sempre passare da approvazione umana.
