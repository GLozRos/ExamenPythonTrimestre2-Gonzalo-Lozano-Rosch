from pydantic import BaseModel, Field
from typing import Optional

class IncidenciaBase(BaseModel):
    titulo: str = Field(..., max_length=100)
    descripcion: Optional[str] = None
    prioridad: Optional[str] = Field(default=None, max_length=20)
    estado: Optional[str] = Field(default=None, max_length=20)

class IncidenciaCreate(IncidenciaBase):
    pass

class IncidenciaOut(IncidenciaBase):
    id: int

    class Config:
        from_attributes = True
