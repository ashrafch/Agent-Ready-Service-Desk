from fastapi import APIRouter, Depends
from sqlmodel import Session, select

from app.database import get_session
from app.models import AuditLog
from app.schemas import AuditLogRead

router = APIRouter(prefix="/audit-logs", tags=["audit"])


@router.get("", response_model=list[AuditLogRead])
def list_audit_logs(session: Session = Depends(get_session)) -> list[AuditLog]:
    return list(session.exec(select(AuditLog).order_by(AuditLog.created_at.desc()).limit(100)).all())
