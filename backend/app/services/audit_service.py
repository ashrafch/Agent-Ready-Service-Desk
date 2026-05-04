from sqlmodel import Session

from app.models import ActorType, AuditLog


class AuditService:
    def __init__(self, session: Session):
        self.session = session

    def record(
        self,
        *,
        actor_type: ActorType,
        actor_name: str,
        action: str,
        entity_type: str | None = None,
        entity_id: int | None = None,
        payload: dict | None = None,
    ) -> AuditLog:
        log = AuditLog(
            actor_type=actor_type,
            actor_name=actor_name,
            action=action,
            entity_type=entity_type,
            entity_id=entity_id,
            payload=payload or {},
        )
        self.session.add(log)
        self.session.commit()
        self.session.refresh(log)
        return log
