from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select

from app.database import get_session
from app.models import ActorType, Customer, Machine
from app.schemas import MachineCreate, MachineRead, MachineUpdate
from app.services.audit_service import AuditService

router = APIRouter(tags=["machines"])


def ensure_customer(session: Session, customer_id: int) -> None:
    if not session.get(Customer, customer_id):
        raise HTTPException(status_code=404, detail="Customer not found")


@router.post("/machines", response_model=MachineRead)
def create_machine(payload: MachineCreate, session: Session = Depends(get_session)) -> Machine:
    ensure_customer(session, payload.customer_id)
    machine = Machine.model_validate(payload)
    session.add(machine)
    session.commit()
    session.refresh(machine)
    AuditService(session).record(
        actor_type=ActorType.human,
        actor_name="web_user",
        action="machine_created",
        entity_type="machine",
        entity_id=machine.id,
        payload={"customer_id": machine.customer_id, "name": machine.name},
    )
    return machine


@router.get("/machines", response_model=list[MachineRead])
def list_machines(session: Session = Depends(get_session)) -> list[Machine]:
    return list(session.exec(select(Machine).order_by(Machine.name)).all())


@router.get("/machines/{machine_id}", response_model=MachineRead)
def get_machine(machine_id: int, session: Session = Depends(get_session)) -> Machine:
    machine = session.get(Machine, machine_id)
    if not machine:
        raise HTTPException(status_code=404, detail="Machine not found")
    return machine


@router.get("/customers/{customer_id}/machines", response_model=list[MachineRead])
def list_customer_machines(customer_id: int, session: Session = Depends(get_session)) -> list[Machine]:
    ensure_customer(session, customer_id)
    return list(session.exec(select(Machine).where(Machine.customer_id == customer_id)).all())


@router.put("/machines/{machine_id}", response_model=MachineRead)
def update_machine(machine_id: int, payload: MachineUpdate, session: Session = Depends(get_session)) -> Machine:
    machine = session.get(Machine, machine_id)
    if not machine:
        raise HTTPException(status_code=404, detail="Machine not found")
    updates = payload.model_dump(exclude_unset=True)
    if "customer_id" in updates and updates["customer_id"] is not None:
        ensure_customer(session, updates["customer_id"])
    for key, value in updates.items():
        setattr(machine, key, value)
    machine.updated_at = datetime.now(timezone.utc)
    session.add(machine)
    session.commit()
    session.refresh(machine)
    AuditService(session).record(
        actor_type=ActorType.human,
        actor_name="web_user",
        action="machine_updated",
        entity_type="machine",
        entity_id=machine.id,
        payload=updates,
    )
    return machine


@router.delete("/machines/{machine_id}")
def delete_machine(machine_id: int, session: Session = Depends(get_session)) -> dict:
    machine = session.get(Machine, machine_id)
    if not machine:
        raise HTTPException(status_code=404, detail="Machine not found")
    session.delete(machine)
    session.commit()
    AuditService(session).record(
        actor_type=ActorType.human,
        actor_name="web_user",
        action="machine_deleted",
        entity_type="machine",
        entity_id=machine_id,
        payload={},
    )
    return {"status": "deleted"}
