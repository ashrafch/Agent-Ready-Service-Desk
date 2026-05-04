from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select

from app.database import get_session
from app.models import ActorType, Customer, Intervention, Machine
from app.schemas import GenerateReportResponse, InterventionCreate, InterventionRead, InterventionUpdate
from app.services.audit_service import AuditService
from app.services.report_service import ReportService

router = APIRouter(tags=["interventions"])


def ensure_references(session: Session, customer_id: int, machine_id: int | None) -> None:
    if not session.get(Customer, customer_id):
        raise HTTPException(status_code=404, detail="Customer not found")
    if machine_id is not None:
        machine = session.get(Machine, machine_id)
        if not machine:
            raise HTTPException(status_code=404, detail="Machine not found")
        if machine.customer_id != customer_id:
            raise HTTPException(status_code=400, detail="Machine does not belong to the selected customer")


@router.post("/interventions", response_model=InterventionRead)
def create_intervention(payload: InterventionCreate, session: Session = Depends(get_session)) -> Intervention:
    ensure_references(session, payload.customer_id, payload.machine_id)
    intervention = Intervention.model_validate(payload)
    session.add(intervention)
    session.commit()
    session.refresh(intervention)
    AuditService(session).record(
        actor_type=ActorType.agent if intervention.created_by_agent else ActorType.human,
        actor_name="agent" if intervention.created_by_agent else "web_user",
        action="intervention_created",
        entity_type="intervention",
        entity_id=intervention.id,
        payload={"title": intervention.title, "status": intervention.status.value},
    )
    return intervention


@router.get("/interventions", response_model=list[InterventionRead])
def list_interventions(session: Session = Depends(get_session)) -> list[Intervention]:
    return list(session.exec(select(Intervention).order_by(Intervention.created_at.desc())).all())


@router.get("/interventions/{intervention_id}", response_model=InterventionRead)
def get_intervention(intervention_id: int, session: Session = Depends(get_session)) -> Intervention:
    intervention = session.get(Intervention, intervention_id)
    if not intervention:
        raise HTTPException(status_code=404, detail="Intervention not found")
    return intervention


@router.get("/customers/{customer_id}/interventions", response_model=list[InterventionRead])
def list_customer_interventions(customer_id: int, session: Session = Depends(get_session)) -> list[Intervention]:
    if not session.get(Customer, customer_id):
        raise HTTPException(status_code=404, detail="Customer not found")
    return list(session.exec(select(Intervention).where(Intervention.customer_id == customer_id)).all())


@router.put("/interventions/{intervention_id}", response_model=InterventionRead)
def update_intervention(
    intervention_id: int,
    payload: InterventionUpdate,
    session: Session = Depends(get_session),
) -> Intervention:
    intervention = session.get(Intervention, intervention_id)
    if not intervention:
        raise HTTPException(status_code=404, detail="Intervention not found")
    updates = payload.model_dump(exclude_unset=True)
    customer_id = updates.get("customer_id", intervention.customer_id)
    machine_id = updates.get("machine_id", intervention.machine_id)
    ensure_references(session, customer_id, machine_id)
    for key, value in updates.items():
        setattr(intervention, key, value)
    intervention.updated_at = datetime.now(timezone.utc)
    session.add(intervention)
    session.commit()
    session.refresh(intervention)
    AuditService(session).record(
        actor_type=ActorType.human,
        actor_name="web_user",
        action="intervention_updated",
        entity_type="intervention",
        entity_id=intervention.id,
        payload=updates,
    )
    return intervention


@router.post("/interventions/{intervention_id}/generate-report", response_model=GenerateReportResponse)
def generate_report_for_intervention(
    intervention_id: int,
    session: Session = Depends(get_session),
) -> GenerateReportResponse:
    intervention = session.get(Intervention, intervention_id)
    if not intervention:
        raise HTTPException(status_code=404, detail="Intervention not found")
    report = ReportService().generate_report(intervention.raw_notes)
    intervention.generated_report = report
    intervention.updated_at = datetime.now(timezone.utc)
    session.add(intervention)
    session.commit()
    AuditService(session).record(
        actor_type=ActorType.human,
        actor_name="web_user",
        action="report_generated",
        entity_type="intervention",
        entity_id=intervention.id,
        payload={"source": "intervention"},
    )
    return GenerateReportResponse(report=report)
