from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session

from app.database import get_session
from app.models import ActorType, Customer, Intervention, RiskLevel
from app.schemas import (
    AgentCreateInterventionDraftRequest,
    AgentPrepareCustomerEmailRequest,
    GenerateReportRequest,
    GenerateReportResponse,
)
from app.services.agent_service import AgentService
from app.services.approval_service import ApprovalService
from app.services.audit_service import AuditService
from app.services.report_service import ReportService

router = APIRouter(prefix="/agent", tags=["agent"])


@router.get("/manifest")
def manifest(session: Session = Depends(get_session)) -> dict:
    return AgentService(session).manifest()


@router.get("/state")
def state(session: Session = Depends(get_session)) -> dict:
    return AgentService(session).state()


@router.get("/actions")
def actions(session: Session = Depends(get_session)) -> dict:
    return AgentService(session).actions()


@router.post("/actions/create_intervention_draft")
def create_intervention_draft(
    payload: AgentCreateInterventionDraftRequest,
    session: Session = Depends(get_session),
) -> dict:
    if not session.get(Customer, payload.customer_id):
        raise HTTPException(status_code=404, detail="Customer not found")

    approval = ApprovalService(session).create_request(
        action_type="create_intervention_draft",
        risk_level=RiskLevel.medium,
        payload=payload.model_dump(),
        summary=(
            f"Draft intervention requested for customer {payload.customer_id}"
            f" on machine {payload.machine_id or 'n/a'}. Estimated hours: {payload.estimated_hours or 0}."
        ),
        requested_by=ActorType.agent,
    )
    AuditService(session).record(
        actor_type=ActorType.agent,
        actor_name="AI Agent",
        action="agent_create_intervention_draft_requested",
        entity_type="approval_request",
        entity_id=approval.id,
        payload={"result": "pending_approval", **payload.model_dump()},
    )
    return {
        "status": "pending_approval",
        "approval_request_id": approval.id,
        "summary": approval.summary,
    }


@router.post("/actions/generate_report", response_model=GenerateReportResponse)
def generate_report(payload: GenerateReportRequest, session: Session = Depends(get_session)) -> GenerateReportResponse:
    report = ReportService().generate_report(payload.raw_notes)
    AuditService(session).record(
        actor_type=ActorType.agent,
        actor_name="AI Agent",
        action="agent_generate_report",
        entity_type=None,
        entity_id=None,
        payload={"result": "completed"},
    )
    return GenerateReportResponse(report=report)


@router.post("/actions/prepare_customer_email")
def prepare_customer_email(
    payload: AgentPrepareCustomerEmailRequest,
    session: Session = Depends(get_session),
) -> dict:
    customer = session.get(Customer, payload.customer_id)
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")
    intervention = session.get(Intervention, payload.intervention_id) if payload.intervention_id else None
    if payload.intervention_id and not intervention:
        raise HTTPException(status_code=404, detail="Intervention not found")

    subject = "Riepilogo intervento tecnico"
    body = (
        f"Gentile {customer.main_contact_name or 'cliente'},\n\n"
        "le inviamo una bozza di riepilogo relativa alle attività di assistenza tecnica. "
        f"Finalità: {payload.purpose}. "
        f"Cliente: {customer.name}."
    )
    approval = ApprovalService(session).create_request(
        action_type="prepare_customer_email",
        risk_level=RiskLevel.high,
        payload={**payload.model_dump(), "email_subject": subject, "email_body": body},
        summary=f"Email draft prepared for {customer.name}. Human approval required before sending.",
        requested_by=ActorType.agent,
    )
    AuditService(session).record(
        actor_type=ActorType.agent,
        actor_name="AI Agent",
        action="agent_prepare_customer_email_requested",
        entity_type="approval_request",
        entity_id=approval.id,
        payload={"result": "pending_approval"},
    )
    return {
        "status": "pending_approval",
        "approval_request_id": approval.id,
        "email_subject": subject,
        "email_body": body,
    }
