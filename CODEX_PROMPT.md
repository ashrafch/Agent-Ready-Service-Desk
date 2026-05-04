# Codex Prompt — Agent-Ready Service Portal

Sei un coding agent incaricato di sviluppare il progetto `Agent-Ready Service Portal`.

Leggi questi file prima di modificare codice:

1. `README.md`
2. `PROJECT_SPEC.md`
3. `ARCHITECTURE.md`
4. `AGENT_CONTRACT.md`
5. `TASKS.md`
6. `CODING_RULES.md`

## Obiettivo

Costruisci un MVP B2B per la gestione dell'assistenza tecnica industriale, con backend FastAPI e frontend React + Vite + Mantine UI.

Il progetto deve permettere a utenti umani di gestire clienti, macchine, interventi e pacchetti ore. Inoltre deve esporre un layer agentico che consenta a un agente AI di leggere lo stato, scoprire azioni disponibili e creare bozze operative soggette ad approvazione umana.

## Regola principale

Non implementare tutto insieme. Procedi per step piccoli e funzionanti. Dopo ogni step il progetto deve avviarsi senza errori.

## Primo obiettivo di sviluppo

Crea la struttura iniziale della repo:

```text
backend/
  app/
    main.py
    config.py
    database.py
    models.py
    schemas.py
    routes/
      customers.py
      machines.py
      interventions.py
      approvals.py
      agent.py
    services/
      report_service.py
      agent_service.py
      audit_service.py
  requirements.txt

frontend/
  src/
    main.tsx
    App.tsx
    api/
      client.ts
    pages/
      DashboardPage.tsx
      CustomersPage.tsx
      MachinesPage.tsx
      InterventionsPage.tsx
      ApprovalsPage.tsx
      AgentPage.tsx
    components/
      AppShellLayout.tsx
  package.json
  vite.config.ts
  tsconfig.json
```

## Backend MVP

Implementa FastAPI con:

- health check `GET /health`;
- CRUD base clienti;
- CRUD base macchine;
- CRUD base interventi;
- lista approval requests;
- approvazione/rifiuto approval request;
- audit log base;
- endpoint agentici:
  - `GET /agent/manifest`
  - `GET /agent/state`
  - `GET /agent/actions`
  - `POST /agent/actions/create_intervention_draft`
  - `POST /agent/actions/generate_report`
  - `POST /agent/actions/prepare_customer_email`

Per ora usa SQLite e dati persistenti tramite database locale. Evita mock in memoria se possibile.

## Frontend MVP

Implementa una dashboard semplice con Mantine:

- sidebar navigation;
- pagina Dashboard con metriche base;
- pagina Clienti;
- pagina Macchine;
- pagina Interventi;
- pagina Approvals;
- pagina Agent Layer che mostra manifest, state e actions.

La UI deve essere pulita, non perfetta. Priorità: funzionamento, chiarezza, flussi verificabili.

## AI MVP

Non chiamare API esterne finché non richiesto. Implementa un `ReportService` deterministico che prende note grezze e genera una bozza report professionale. La struttura deve permettere in futuro di sostituirlo con un LLM.

Esempio:

Input:

```json
{
  "raw_notes": "camera 2 non leggeva bene, controllata luce, sistemato threshold, test ok"
}
```

Output:

```json
{
  "report": "Durante l'intervento è stata analizzata l'anomalia relativa alla camera 2..."
}
```

## Sicurezza e governance

Azioni sensibili devono creare una approval request, non modificare direttamente dati critici.

Azioni sensibili:

- invio email cliente;
- conferma intervento;
- modifica ore residue;
- chiusura intervento;
- eliminazione dati.

Per l'MVP non serve autenticazione completa, ma il codice deve essere strutturato per aggiungerla.

## Qualità attesa

- codice leggibile;
- nomi chiari;
- separazione route/service/model;
- validazione con Pydantic;
- error handling base;
- niente overengineering;
- niente dipendenze inutili;
- README aggiornato se aggiungi comandi o decisioni importanti.

## Output richiesto da Codex

Quando completi uno step, comunica:

1. file modificati;
2. cosa è stato implementato;
3. come avviare/testare;
4. eventuali limiti o TODO tecnici.
