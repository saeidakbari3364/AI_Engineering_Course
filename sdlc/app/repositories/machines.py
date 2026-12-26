from sqlalchemy.orm import Session
from sqlalchemy import select
from app.models.machine import Machine


def get_by_id(db: Session, machine_id: int) -> Machine | None:
    return db.get(Machine, machine_id)


def get_by_name(db: Session, name: str) -> Machine | None:
    return db.scalar(select(Machine).where(Machine.name == name))


def get_machines_by_owner(db: Session, owner_id: int) -> list[Machine]:
    return db.scalars(
        select(Machine).where(Machine.owner_id == owner_id)
    ).all()


def create_machine(db: Session, *, name: str, owner_id: int) -> Machine:
    machine = Machine(name=name, owner_id=owner_id)
    db.add(machine)
    db.commit()
    db.refresh(machine)
    return machine


def delete_machine(db: Session, machine_id: int) -> bool:
    machine = get_by_id(db, machine_id)
    if not machine:
        return False
    db.delete(machine)
    db.commit()
    return True