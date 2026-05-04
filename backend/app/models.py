from datetime import date, datetime, timezone
from enum import Enum
from typing import Optional

from sqlalchemy import JSON, Column
from sqlmodel import Field, Relationship, SQLModel


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


class InterventionStatus(str, Enum):
    draft = "draft"
    open = "open"
    pending_approval = "pending_approval"
    completed = "completed"
    cancelled = "cancelled"


class ApprovalStatus(str, Enum):
    pending = "pending"
    approved = "approved"
    rejected = "rejected"


class RiskLevel(str, Enum):
    low = "low"
    medium = "medium"
    high = "high"


class ActorType(str, Enum):
    human = "human"
    agent = "agent"
    system = "system"


class Customer(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    company_code: str | None = Field(default=None, index=True)
    main_contact_name: str | None = None
    main_contact_email: str | None = None
    phone: str | None = None
    country: str | None = None
    city: str | None = None
    notes: str | None = None
    support_hours_total: float = 0
    support_hours_used: float = 0
    created_at: datetime = Field(default_factory=utc_now)
    updated_at: datetime = Field(default_factory=utc_now)

    machines: list["Machine"] = Relationship(back_populates="customer")
    interventions: list["Intervention"] = Relationship(back_populates="customer")


class Machine(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    customer_id: int = Field(foreign_key="customer.id", index=True)
    name: str
    serial_number: str | None = Field(default=None, index=True)
    model: str | None = None
    machine_type: str | None = None
    installation_date: date | None = None
    location: str | None = None
    notes: str | None = None
    created_at: datetime = Field(default_factory=utc_now)
    updated_at: datetime = Field(default_factory=utc_now)

    customer: Customer = Relationship(back_populates="machines")
    interventions: list["Intervention"] = Relationship(back_populates="machine")


class Intervention(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    customer_id: int = Field(foreign_key="customer.id", index=True)
    machine_id: int | None = Field(default=None, foreign_key="machine.id", index=True)
    title: str
    status: InterventionStatus = InterventionStatus.draft
    raw_notes: str
    generated_report: str | None = None
    hours_used: float = 0
    intervention_date: date | None = None
    technician_name: str | None = None
    created_by_agent: bool = False
    created_at: datetime = Field(default_factory=utc_now)
    updated_at: datetime = Field(default_factory=utc_now)

    customer: Customer = Relationship(back_populates="interventions")
    machine: Machine | None = Relationship(back_populates="interventions")


class ApprovalRequest(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    action_type: str = Field(index=True)
    status: ApprovalStatus = Field(default=ApprovalStatus.pending, index=True)
    risk_level: RiskLevel
    payload: dict = Field(default_factory=dict, sa_column=Column(JSON))
    summary: str
    requested_by: ActorType
    reviewed_by: str | None = None
    created_at: datetime = Field(default_factory=utc_now)
    reviewed_at: datetime | None = None


class AuditLog(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    actor_type: ActorType = Field(index=True)
    actor_name: str
    action: str = Field(index=True)
    entity_type: str | None = Field(default=None, index=True)
    entity_id: int | None = Field(default=None, index=True)
    payload: dict = Field(default_factory=dict, sa_column=Column(JSON))
    created_at: datetime = Field(default_factory=utc_now, index=True)
