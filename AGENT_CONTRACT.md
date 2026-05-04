# Agent Contract — Agent-Ready Service Portal

Questo documento definisce il contratto minimo del layer agentico.

## Obiettivo

Permettere a un agente AI di capire cosa può fare nel sistema, quale stato è disponibile e quali azioni può preparare o richiedere, senza affidarsi a scraping fragile dell'interfaccia grafica.

## Endpoint minimi

### GET `/agent/manifest`

Restituisce identità, versione, dominio e capacità del sistema.

Risposta esempio:

```json
{
  "app_name": "Agent-Ready Service Portal",
  "version": "0.1.0",
  "domain": "industrial_service_operations",
  "description": "B2B service operations portal for human users and AI agents.",
  "capabilities": [
    {
      "id": "search_customer",
      "description": "Search customers by name, city, country or contact email.",
      "risk_level": "low",
      "requires_approval": false
    },
    {
      "id": "create_intervention_draft",
      "description": "Create a draft technical intervention from structured input.",
      "risk_level": "medium",
      "requires_approval": true
    },
    {
      "id": "generate_report",
      "description": "Generate a professional technical report from raw notes.",
      "risk_level": "low",
      "requires_approval": false
    },
    {
      "id": "prepare_customer_email",
      "description": "Prepare a customer email draft related to an intervention.",
      "risk_level": "high",
      "requires_approval": true
    },
    {
      "id": "update_customer_hours",
      "description": "Update consumed support hours for a customer.",
      "risk_level": "high",
      "requires_approval": true
    }
  ]
}
```

### GET `/agent/state`

Restituisce uno stato sintetico del sistema utile all'agente.

Esempio:

```json
{
  "customers_count": 12,
  "machines_count": 28,
  "open_interventions_count": 5,
  "pending_approvals_count": 3,
  "available_next_actions": [
    "search_customer",
    "create_intervention_draft",
    "generate_report",
    "prepare_customer_email"
  ]
}
```

### GET `/agent/actions`

Restituisce la lista delle azioni disponibili con schema compatto.

Esempio:

```json
{
  "actions": [
    {
      "id": "create_intervention_draft",
      "method": "POST",
      "path": "/agent/actions/create_intervention_draft",
      "risk_level": "medium",
      "requires_approval": true,
      "input_schema": {
        "customer_id": "integer|required",
        "machine_id": "integer|optional",
        "title": "string|required",
        "raw_notes": "string|required",
        "estimated_hours": "number|optional",
        "technician_name": "string|optional"
      }
    }
  ]
}
```

## Azioni MVP

### POST `/agent/actions/create_intervention_draft`

Crea una bozza intervento o una approval request.

Input:

```json
{
  "customer_id": 1,
  "machine_id": 2,
  "title": "Camera 2 inspection anomaly",
  "raw_notes": "Camera 2 was not detecting the sealing area correctly. Lighting checked and threshold adjusted.",
  "estimated_hours": 2,
  "technician_name": "AI Agent"
}
```

Output atteso:

```json
{
  "status": "pending_approval",
  "approval_request_id": 10,
  "summary": "Draft intervention requested for customer 1 on machine 2. Estimated hours: 2."
}
```

### POST `/agent/actions/generate_report`

Genera report da note grezze.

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

### POST `/agent/actions/prepare_customer_email`

Prepara una email cliente. Deve sempre generare approval request.

Input:

```json
{
  "customer_id": 1,
  "intervention_id": 5,
  "purpose": "send_intervention_summary",
  "tone": "professional"
}
```

Output:

```json
{
  "status": "pending_approval",
  "approval_request_id": 11,
  "email_subject": "Riepilogo intervento tecnico",
  "email_body": "Gentile cliente,..."
}
```

## Risk level

### Low

Azioni informative o generative che non modificano dati critici.

Esempi:

- generare report;
- cercare cliente;
- leggere stato.

### Medium

Azioni che creano bozze o modificano dati non definitivi.

Esempi:

- creare bozza intervento;
- preparare riepilogo;
- proporre modifica dati.

### High

Azioni che comunicano all'esterno o modificano dati economici/operativi.

Esempi:

- inviare email;
- scalare ore;
- chiudere intervento;
- cancellare dati.

## Regola approval

Nell'MVP:

- low: eseguibile;
- medium: preferibilmente approval se crea entità operative;
- high: sempre approval.

## Audit obbligatorio

Ogni azione chiamata da `/agent/actions/*` deve produrre un audit log con:

- actor_type = `agent`;
- action;
- payload;
- esito;
- timestamp.
