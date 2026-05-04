const API_BASE_URL = import.meta.env.VITE_API_BASE_URL ?? 'http://127.0.0.1:8000';

async function request<T>(path: string, options: RequestInit = {}): Promise<T> {
  const response = await fetch(`${API_BASE_URL}${path}`, {
    headers: {
      'Content-Type': 'application/json',
      ...options.headers,
    },
    ...options,
  });

  if (!response.ok) {
    const body = await response.json().catch(() => ({ detail: response.statusText }));
    throw new Error(body.detail ?? 'API request failed');
  }

  return response.json() as Promise<T>;
}

export type Customer = {
  id: number;
  name: string;
  company_code?: string | null;
  main_contact_name?: string | null;
  main_contact_email?: string | null;
  phone?: string | null;
  country?: string | null;
  city?: string | null;
  notes?: string | null;
  support_hours_total: number;
  support_hours_used: number;
  support_hours_remaining: number;
};

export type Machine = {
  id: number;
  customer_id: number;
  name: string;
  serial_number?: string | null;
  model?: string | null;
  machine_type?: string | null;
  location?: string | null;
};

export type Intervention = {
  id: number;
  customer_id: number;
  machine_id?: number | null;
  title: string;
  status: string;
  raw_notes: string;
  generated_report?: string | null;
  hours_used: number;
  technician_name?: string | null;
};

export type Approval = {
  id: number;
  action_type: string;
  status: string;
  risk_level: string;
  summary: string;
  requested_by: string;
  reviewed_by?: string | null;
  payload: Record<string, unknown>;
};

export const api = {
  health: () => request<{ status: string }>('/health'),
  customers: () => request<Customer[]>('/customers'),
  createCustomer: (payload: Partial<Customer>) =>
    request<Customer>('/customers', { method: 'POST', body: JSON.stringify(payload) }),
  machines: () => request<Machine[]>('/machines'),
  createMachine: (payload: Partial<Machine>) =>
    request<Machine>('/machines', { method: 'POST', body: JSON.stringify(payload) }),
  interventions: () => request<Intervention[]>('/interventions'),
  createIntervention: (payload: Partial<Intervention>) =>
    request<Intervention>('/interventions', { method: 'POST', body: JSON.stringify(payload) }),
  generateReport: (id: number) =>
    request<{ report: string }>(`/interventions/${id}/generate-report`, { method: 'POST' }),
  approvals: () => request<Approval[]>('/approvals'),
  approve: (id: number) =>
    request<Approval>(`/approvals/${id}/approve`, {
      method: 'POST',
      body: JSON.stringify({ reviewed_by: 'Service Manager' }),
    }),
  reject: (id: number) =>
    request<Approval>(`/approvals/${id}/reject`, {
      method: 'POST',
      body: JSON.stringify({ reviewed_by: 'Service Manager' }),
    }),
  agentManifest: () => request<Record<string, unknown>>('/agent/manifest'),
  agentState: () => request<Record<string, unknown>>('/agent/state'),
  agentActions: () => request<Record<string, unknown>>('/agent/actions'),
  createAgentDraft: (payload: Record<string, unknown>) =>
    request<Record<string, unknown>>('/agent/actions/create_intervention_draft', {
      method: 'POST',
      body: JSON.stringify(payload),
    }),
};
