from datetime import date, datetime
from typing import Any

from pydantic import BaseModel, ConfigDict, EmailStr, Field, computed_field

from app.models import ApprovalStatus, InterventionStatus, RiskLevel


class CustomerBase(BaseModel):
    name: str
    company_code: str | None = None
    main_contact_name: str | None = None
    main_contact_email: EmailStr | None = None
    phone: str | None = None
    country: str | None = None
    city: str | None = None
    notes: str | None = None
    support_hours_total: float = Field(default=0, ge=0)
    support_hours_used: float = Field(default=0, ge=0)


class CustomerCreate(CustomerBase):
    pass


class CustomerUpdate(BaseModel):
    name: str | None = None
    company_code: str | None = None
    main_contact_name: str | None = None
    main_contact_email: EmailStr | None = None
    phone: str | None = None
    country: str | None = None
    city: str | None = None
    notes: str | None = None
    support_hours_total: float | None = Field(default=None, ge=0)
    support_hours_used: float | None = Field(default=None, ge=0)


class CustomerRead(CustomerBase):
    id: int
    created_at: datetime
    updated_at: datetime
    model_config = ConfigDict(from_attributes=True)

    @computed_field
    @property
    def support_hours_remaining(self) -> float:
        return max(self.support_hours_total - self.support_hours_used, 0)


class MachineBase(BaseModel):
    customer_id: int
    name: str
    serial_number: str | None = None
    model: str | None = None
    machine_type: str | None = None
    installation_date: date | None = None
    location: str | None = None
    notes: str | None = None


class MachineCreate(MachineBase):
    pass


class MachineUpdate(BaseModel):
    customer_id: int | None = None
    name: str | None = None
    serial_number: str | None = None
    model: str | None = None
    machine_type: str | None = None
    installation_date: date | None = None
    location: str | None = None
    notes: str | None = None


class MachineRead(MachineBase):
    id: int
    created_at: datetime
    updated_at: datetime
    model_config = ConfigDict(from_attributes=True)


class InterventionBase(BaseModel):
    customer_id: int
    machine_id: int | None = None
    title: str
    status: InterventionStatus = InterventionStatus.draft
    raw_notes: str
    generated_report: str | None = None
    hours_used: float = Field(default=0, ge=0)
    intervention_date: date | None = None
    technician_name: str | None = None
    created_by_agent: bool = False


class InterventionCreate(InterventionBase):
    pass


class InterventionUpdate(BaseModel):
    customer_id: int | None = None
    machine_id: int | None = None
    title: str | None = None
    status: InterventionStatus | None = None
    raw_notes: str | None = None
    generated_report: str | None = None
    hours_used: float | None = Field(default=None, ge=0)
    intervention_date: date | None = None
    technician_name: str | None = None


class InterventionRead(InterventionBase):
    id: int
    created_at: datetime
    updated_at: datetime
    model_config = ConfigDict(from_attributes=True)


class GenerateReportRequest(BaseModel):
    raw_notes: str


class GenerateReportResponse(BaseModel):
    report: str


class ApprovalRead(BaseModel):
    id: int
    action_type: str
    status: ApprovalStatus
    risk_level: RiskLevel
    payload: dict[str, Any]
    summary: str
    requested_by: str
    reviewed_by: str | None
    created_at: datetime
    reviewed_at: datetime | None
    model_config = ConfigDict(from_attributes=True)


class ReviewApprovalRequest(BaseModel):
    reviewed_by: str = "Service Manager"


class AuditLogRead(BaseModel):
    id: int
    actor_type: str
    actor_name: str
    action: str
    entity_type: str | None
    entity_id: int | None
    payload: dict[str, Any]
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)


class AgentCreateInterventionDraftRequest(BaseModel):
    customer_id: int
    machine_id: int | None = None
    title: str
    raw_notes: str
    estimated_hours: float | None = Field(default=0, ge=0)
    technician_name: str | None = "AI Agent"


class AgentPrepareCustomerEmailRequest(BaseModel):
    customer_id: int
    intervention_id: int | None = None
    purpose: str
    tone: str = "professional"
