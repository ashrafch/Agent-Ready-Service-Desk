from datetime import date

from sqlmodel import Session

from app.database import engine, has_rows
from app.models import Customer, Intervention, InterventionStatus, Machine


def seed_demo_data() -> None:
    if has_rows(Customer):
        return

    with Session(engine) as session:
        customer = Customer(
            name="Northwind Packaging",
            company_code="NW-PACK",
            main_contact_name="Elena Rossi",
            main_contact_email="elena.rossi@example.com",
            phone="+39 02 5550101",
            country="Italy",
            city="Bologna",
            notes="Key account for packaging lines.",
            support_hours_total=80,
            support_hours_used=18,
        )
        session.add(customer)
        session.commit()
        session.refresh(customer)

        machine = Machine(
            customer_id=customer.id,
            name="Vision Line 4",
            serial_number="VL4-2024-118",
            model="VX-400",
            machine_type="Inspection system",
            installation_date=date(2024, 9, 12),
            location="Plant 2",
            notes="Camera calibration requires quarterly checks.",
        )
        session.add(machine)
        session.commit()
        session.refresh(machine)

        intervention = Intervention(
            customer_id=customer.id,
            machine_id=machine.id,
            title="Camera threshold verification",
            status=InterventionStatus.open,
            raw_notes="Camera 2 unstable detection. Checked lighting and adjusted threshold. Test cycle passed.",
            hours_used=2.5,
            intervention_date=date.today(),
            technician_name="Marco Bianchi",
        )
        session.add(intervention)
        session.commit()
