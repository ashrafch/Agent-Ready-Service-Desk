from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select

from app.database import get_session
from app.models import ActorType, Customer
from app.schemas import CustomerCreate, CustomerRead, CustomerUpdate
from app.services.audit_service import AuditService

router = APIRouter(prefix="/customers", tags=["customers"])


@router.post("", response_model=CustomerRead)
def create_customer(payload: CustomerCreate, session: Session = Depends(get_session)) -> Customer:
    customer = Customer.model_validate(payload)
    session.add(customer)
    session.commit()
    session.refresh(customer)
    AuditService(session).record(
        actor_type=ActorType.human,
        actor_name="web_user",
        action="customer_created",
        entity_type="customer",
        entity_id=customer.id,
        payload={"name": customer.name},
    )
    return customer


@router.get("", response_model=list[CustomerRead])
def list_customers(session: Session = Depends(get_session)) -> list[Customer]:
    return list(session.exec(select(Customer).order_by(Customer.name)).all())


@router.get("/{customer_id}", response_model=CustomerRead)
def get_customer(customer_id: int, session: Session = Depends(get_session)) -> Customer:
    customer = session.get(Customer, customer_id)
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")
    return customer


@router.put("/{customer_id}", response_model=CustomerRead)
def update_customer(
    customer_id: int,
    payload: CustomerUpdate,
    session: Session = Depends(get_session),
) -> Customer:
    customer = session.get(Customer, customer_id)
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")

    for key, value in payload.model_dump(exclude_unset=True).items():
        setattr(customer, key, value)
    customer.updated_at = datetime.now(timezone.utc)
    session.add(customer)
    session.commit()
    session.refresh(customer)
    AuditService(session).record(
        actor_type=ActorType.human,
        actor_name="web_user",
        action="customer_updated",
        entity_type="customer",
        entity_id=customer.id,
        payload=payload.model_dump(exclude_unset=True),
    )
    return customer


@router.delete("/{customer_id}")
def delete_customer(customer_id: int, session: Session = Depends(get_session)) -> dict:
    customer = session.get(Customer, customer_id)
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")
    session.delete(customer)
    session.commit()
    AuditService(session).record(
        actor_type=ActorType.human,
        actor_name="web_user",
        action="customer_deleted",
        entity_type="customer",
        entity_id=customer_id,
        payload={},
    )
    return {"status": "deleted"}
