# Project Spec — Agent-Ready Service Portal

## Visione

Piattaforma B2B per reparti service industriali. L'obiettivo è centralizzare clienti, macchine, interventi, ore assistenza e report tecnici, rendendo il processo operativo pronto per agenti AI.

Il prodotto deve essere utile anche senza AI. L'agent layer è un'estensione controllata che permette automazione, preparazione bozze e suggerimenti.

## Target iniziale

- aziende di macchine automatiche;
- system integrator;
- aziende di automazione industriale;
- aziende con reparto service tecnico;
- produttori di impianti custom;
- aziende che fanno assistenza su macchine installate presso clienti.

## Problema

I reparti service lavorano con dati dispersi tra email, Excel, gestionali, PDF, cartelle condivise, database macchina e conoscenza dei tecnici. Questo causa:

- perdita di storico tecnico;
- report scritti male o incompleti;
- difficoltà a controllare pacchetti ore;
- onboarding lento dei tecnici junior;
- poca tracciabilità;
- tempi amministrativi alti.

## Soluzione MVP

Un portale web con:

- clienti;
- macchine installate;
- interventi tecnici;
- pacchetti ore;
- report generabili da note grezze;
- approval center;
- audit log;
- endpoint agentici.

## Entità principali

### Customer

Campi minimi:

- id;
- name;
- company_code opzionale;
- main_contact_name;
- main_contact_email;
- phone;
- country;
- city;
- notes;
- support_hours_total;
- support_hours_used;
- support_hours_remaining calcolabile;
- created_at;
- updated_at.

### Machine

Campi minimi:

- id;
- customer_id;
- name;
- serial_number;
- model;
- machine_type;
- installation_date;
- location;
- notes;
- created_at;
- updated_at.

### Intervention

Campi minimi:

- id;
- customer_id;
- machine_id opzionale;
- title;
- status: draft, open, pending_approval, completed, cancelled;
- raw_notes;
- generated_report;
- hours_used;
- intervention_date;
- technician_name;
- created_by_agent boolean;
- created_at;
- updated_at.

### ApprovalRequest

Campi minimi:

- id;
- action_type;
- status: pending, approved, rejected;
- risk_level: low, medium, high;
- payload JSON;
- summary;
- requested_by: human, agent;
- reviewed_by opzionale;
- created_at;
- reviewed_at opzionale.

### AuditLog

Campi minimi:

- id;
- actor_type: human, agent, system;
- actor_name;
- action;
- entity_type;
- entity_id;
- payload JSON;
- created_at.

## Flussi MVP

### Creazione intervento manuale

1. utente seleziona cliente;
2. opzionalmente seleziona macchina;
3. inserisce titolo, note grezze e ore usate;
4. genera report;
5. salva intervento.

### Generazione report

1. input: note grezze;
2. output: report professionale;
3. per MVP usare generazione deterministica;
4. in futuro usare LLM.

### Azione agente: create_intervention_draft

1. agente invia cliente, macchina opzionale, titolo, note, ore stimate;
2. sistema crea bozza intervento oppure approval request se richiesto;
3. audit log registra l'azione.

### Azione agente: prepare_customer_email

1. agente genera bozza email;
2. sistema crea approval request;
3. nessuna email viene inviata automaticamente nell'MVP.

## Non-obiettivi MVP

Non implementare subito:

- autenticazione enterprise completa;
- invio email reale;
- pagamenti;
- integrazione ERP;
- MCP completo;
- upload documenti complesso;
- RAG avanzato;
- app mobile.

Il codice deve però essere preparato per estendere queste aree.
