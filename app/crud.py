from sqlalchemy.orm import Session
from . import models, schemas

def get_incidencias(db: Session):
    return db.query(models.Incidencia).all()

def create_incidencia(db: Session, incidencia_in: schemas.IncidenciaCreate):
    incidencia = models.Incidencia(**incidencia_in.model_dump())
    db.add(incidencia)
    db.commit()
    db.refresh(incidencia)
    return incidencia
