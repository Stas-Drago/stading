from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_session
from app.models import Client, Trainer
from app.schemas import ClientCreate, ClientRead, TrainerCreate, TrainerRead

router = APIRouter(tags=["Fitness Club"])


@router.get("/clients", response_model=list[ClientRead])
def get_clients(session: Session = Depends(get_session)):
    return session.scalars(select(Client).order_by(Client.id)).all()


@router.get("/clients/{client_id}", response_model=ClientRead)
def get_client(client_id: int, session: Session = Depends(get_session)):
    client = session.get(Client, client_id)
    if client is None:
        raise HTTPException(status_code=404, detail="Client not found")
    return client


@router.post("/clients", response_model=ClientRead, status_code=status.HTTP_201_CREATED)
def create_client(client_data: ClientCreate, session: Session = Depends(get_session)):
    if session.get(Trainer, client_data.trainer_id) is None:
        raise HTTPException(status_code=404, detail="Trainer not found")

    client = Client(**client_data.model_dump())
    session.add(client)
    session.commit()
    session.refresh(client)
    return client


@router.delete("/clients/{client_id}")
def delete_client(client_id: int, session: Session = Depends(get_session)):
    client = session.get(Client, client_id)
    if client is None:
        raise HTTPException(status_code=404, detail="Client not found")

    session.delete(client)
    session.commit()
    return {"message": "Client deleted successfully", "id": client_id}


@router.get("/trainers", response_model=list[TrainerRead])
def get_trainers(session: Session = Depends(get_session)):
    return session.scalars(select(Trainer).order_by(Trainer.id)).all()


@router.get("/trainers/{trainer_id}", response_model=TrainerRead)
def get_trainer(trainer_id: int, session: Session = Depends(get_session)):
    trainer = session.get(Trainer, trainer_id)
    if trainer is None:
        raise HTTPException(status_code=404, detail="Trainer not found")
    return trainer


@router.post("/trainers", response_model=TrainerRead, status_code=status.HTTP_201_CREATED)
def create_trainer(trainer_data: TrainerCreate, session: Session = Depends(get_session)):
    trainer = Trainer(**trainer_data.model_dump())
    session.add(trainer)
    session.commit()
    session.refresh(trainer)
    return trainer


@router.delete("/trainers/{trainer_id}")
def delete_trainer(trainer_id: int, session: Session = Depends(get_session)):
    trainer = session.get(Trainer, trainer_id)
    if trainer is None:
        raise HTTPException(status_code=404, detail="Trainer not found")

    has_clients = session.scalar(select(Client.id).where(Client.trainer_id == trainer_id))
    if has_clients is not None:
        raise HTTPException(
            status_code=409,
            detail="Trainer cannot be deleted while clients are assigned",
        )

    session.delete(trainer)
    session.commit()
    return {"message": "Trainer deleted successfully", "id": trainer_id}
