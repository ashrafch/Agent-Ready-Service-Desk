from datetime import datetime, timezone

from sqlmodel import Session

from app.models import ActorType, ApprovalRequest, ApprovalStatus, RiskLevel
from app.services.audit_service import AuditService


class ApprovalService:
    def __init__(self, session: Session):
        self.session = session

    def create_request(
        self,
        *,
        action_type: str,
        risk_level: RiskLevel,
        payload: dict,
        summary: str,
        requested_by: ActorType,
    ) -> ApprovalRequest:
        approval = ApprovalRequest(
            action_type=action_type,
            risk_level=risk_level,
            payload=payload,
            summary=summary,
            requested_by=requested_by,
        )
        self.session.add(approval)
        self.session.commit()
        self.session.refresh(approval)
        AuditService(self.session).record(
            actor_type=requested_by,
            actor_name=requested_by.value,
            action="approval_requested",
            entity_type="approval_request",
            entity_id=approval.id,
            payload={"action_type": action_type, "risk_level": risk_level.value},
        )
        return approval

    def review(self, approval: ApprovalRequest, *, approved: bool, reviewed_by: str) -> ApprovalRequest:
        approval.status = ApprovalStatus.approved if approved else ApprovalStatus.rejected
        approval.reviewed_by = reviewed_by
        approval.reviewed_at = datetime.now(timezone.utc)
        self.session.add(approval)
        self.session.commit()
        self.session.refresh(approval)
        AuditService(self.session).record(
            actor_type=ActorType.human,
            actor_name=reviewed_by,
            action="approval_approved" if approved else "approval_rejected",
            entity_type="approval_request",
            entity_id=approval.id,
            payload={"action_type": approval.action_type},
        )
        return approval
