from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select

from app.database import get_session
from app.models import ApprovalRequest
from app.schemas import ApprovalRead, ReviewApprovalRequest
from app.services.approval_service import ApprovalService

router = APIRouter(prefix="/approvals", tags=["approvals"])


@router.get("", response_model=list[ApprovalRead])
def list_approvals(session: Session = Depends(get_session)) -> list[ApprovalRequest]:
    return list(session.exec(select(ApprovalRequest).order_by(ApprovalRequest.created_at.desc())).all())


@router.post("/{approval_id}/approve", response_model=ApprovalRead)
def approve_request(
    approval_id: int,
    payload: ReviewApprovalRequest,
    session: Session = Depends(get_session),
) -> ApprovalRequest:
    approval = session.get(ApprovalRequest, approval_id)
    if not approval:
        raise HTTPException(status_code=404, detail="Approval request not found")
    return ApprovalService(session).review(approval, approved=True, reviewed_by=payload.reviewed_by)


@router.post("/{approval_id}/reject", response_model=ApprovalRead)
def reject_request(
    approval_id: int,
    payload: ReviewApprovalRequest,
    session: Session = Depends(get_session),
) -> ApprovalRequest:
    approval = session.get(ApprovalRequest, approval_id)
    if not approval:
        raise HTTPException(status_code=404, detail="Approval request not found")
    return ApprovalService(session).review(approval, approved=False, reviewed_by=payload.reviewed_by)
