# Coding Rules — Agent-Ready Service Portal

## Regole generali

- Scrivere codice semplice, leggibile e modulare.
- Evitare overengineering.
- Non aggiungere dipendenze non necessarie.
- Ogni file deve avere una responsabilità chiara.
- Preferire nomi espliciti rispetto ad abbreviazioni.
- Dopo ogni modifica importante, il progetto deve restare avviabile.

## Backend

### Struttura

- Route in `app/routes/`.
- Modelli ORM in `models.py`.
- Schemi Pydantic in `schemas.py`.
- Logica business in `services/`.
- Config in `config.py`.
- Database/session in `database.py`.

### Route

Le route devono:

- validare input tramite schema;
- chiamare servizi quando la logica non è banale;
- restituire schema o dict pulito;
- usare `HTTPException` per errori chiari;
- non contenere logica AI complessa.

### Servizi

I servizi devono:

- essere testabili;
- non dipendere direttamente da FastAPI;
- ricevere dati chiari;
- restituire risultati chiari.

### Database

- Usare relazioni semplici.
- Evitare migrazioni Alembic nell'MVP se rallentano, ma lasciare struttura compatibile.
- Usare timestamp `created_at` e `updated_at` dove utile.

### Audit

Ogni azione importante deve creare audit log:

- creazione intervento;
- generazione report;
- azione agentica;
- richiesta approvazione;
- approvazione/rifiuto;
- modifica ore.

## Frontend

### Struttura

- Pagine in `src/pages/`.
- Componenti riutilizzabili in `src/components/`.
- API client in `src/api/`.

### UI

- Usare Mantine UI.
- Layout pulito con sidebar.
- Tabelle semplici per liste.
- Form chiari.
- Mostrare stati loading/error.
- Non puntare alla perfezione grafica nell'MVP.

### API

- Centralizzare base URL.
- Gestire errori base.
- Usare TanStack Query se installato.

## Agent Layer

Ogni azione agentica deve definire:

- `id`;
- descrizione;
- input richiesti;
- output;
- `risk_level`;
- `requires_approval`;
- audit log.

Non permettere azioni high-risk senza approval.

## AI

- Non chiamare provider esterni nell'MVP iniziale.
- Simulare generazione report con servizio deterministico.
- Preparare interfaccia sostituibile in futuro.

## Stile risposta Codex

A fine task, Codex deve indicare:

- file modificati;
- cosa è stato fatto;
- come testare;
- eventuali TODO.
