from sqlalchemy import Column, Integer, String, Text
from .db import Base

class Incidencia(Base):
    __tablename__ = "incidencias"

    id = Column(Integer, primary_key=True, index=True)
    titulo = Column(String(100), nullable=False)
    descripcion = Column(Text, nullable=True)
    prioridad = Column(String(20), nullable=True)
    estado = Column(String(20), nullable=True)

