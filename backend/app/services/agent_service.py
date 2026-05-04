from sqlmodel import Session, func, select

from app.config import settings
from app.models import ApprovalRequest, ApprovalStatus, Customer, Intervention, InterventionStatus, Machine


AGENT_CAPABILITIES = [
    {
        "id": "search_customer",
        "description": "Search customers by name, city, country or contact email.",
        "risk_level": "low",
        "requires_approval": False,
    },
    {
        "id": "create_intervention_draft",
        "description": "Create a draft technical intervention from structured input.",
        "risk_level": "medium",
        "requires_approval": True,
    },
    {
        "id": "generate_report",
        "description": "Generate a professional technical report from raw notes.",
        "risk_level": "low",
        "requires_approval": False,
    },
    {
        "id": "prepare_customer_email",
        "description": "Prepare a customer email draft related to an intervention.",
        "risk_level": "high",
        "requires_approval": True,
    },
    {
        "id": "update_customer_hours",
        "description": "Update consumed support hours for a customer.",
        "risk_level": "high",
        "requires_approval": True,
    },
]


class AgentService:
    def __init__(self, session: Session):
        self.session = session

    def manifest(self) -> dict:
        return {
            "app_name": settings.app_name,
            "version": settings.app_version,
            "domain": "industrial_service_operations",
            "description": "B2B service operations portal for human users and AI agents.",
            "capabilities": AGENT_CAPABILITIES,
        }

    def state(self) -> dict:
        customers_count = self.session.exec(select(func.count(Customer.id))).one()
        machines_count = self.session.exec(select(func.count(Machine.id))).one()
        open_interventions_count = self.session.exec(
            select(func.count(Intervention.id)).where(
                Intervention.status.in_([InterventionStatus.draft, InterventionStatus.open])
            )
        ).one()
        pending_approvals_count = self.session.exec(
            select(func.count(ApprovalRequest.id)).where(ApprovalRequest.status == ApprovalStatus.pending)
        ).one()
        return {
            "customers_count": customers_count,
            "machines_count": machines_count,
            "open_interventions_count": open_interventions_count,
            "pending_approvals_count": pending_approvals_count,
            "available_next_actions": [
                "search_customer",
                "create_intervention_draft",
                "generate_report",
                "prepare_customer_email",
            ],
        }

    def actions(self) -> dict:
        return {
            "actions": [
                {
                    "id": "create_intervention_draft",
                    "method": "POST",
                    "path": "/agent/actions/create_intervention_draft",
                    "risk_level": "medium",
                    "requires_approval": True,
                    "input_schema": {
                        "customer_id": "integer|required",
                        "machine_id": "integer|optional",
                        "title": "string|required",
                        "raw_notes": "string|required",
                        "estimated_hours": "number|optional",
                        "technician_name": "string|optional",
                    },
                },
                {
                    "id": "generate_report",
                    "method": "POST",
                    "path": "/agent/actions/generate_report",
                    "risk_level": "low",
                    "requires_approval": False,
                    "input_schema": {"raw_notes": "string|required"},
                },
                {
                    "id": "prepare_customer_email",
                    "method": "POST",
                    "path": "/agent/actions/prepare_customer_email",
                    "risk_level": "high",
                    "requires_approval": True,
                    "input_schema": {
                        "customer_id": "integer|required",
                        "intervention_id": "integer|optional",
                        "purpose": "string|required",
                        "tone": "string|optional",
                    },
                },
            ]
        }
