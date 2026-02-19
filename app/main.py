from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from .db import get_db
from . import schemas, crud
from .security import authenticate_user, create_access_token
from .deps import get_current_user

app = FastAPI(title="API Incidencias")

@app.get("/incidencias", response_model=list[schemas.IncidenciaOut])
def listar_incidencias(db: Session = Depends(get_db)):
    # listar incidencias desde MySQL
    return crud.get_incidencias(db)

@app.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    # metemos el usuario con el token JWT
    user = authenticate_user(form_data.username, form_data.password)
    if not user:
        raise HTTPException(status_code=401, detail="Credenciales inválidas")
    token = create_access_token({"sub": user["username"]})
    return {"access_token": token, "token_type": "bearer"}

@app.post("/incidencias", response_model=schemas.IncidenciaOut)
def crear_incidencia(
    incidencia_in: schemas.IncidenciaCreate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),  
):
    # post de incidencia protegido, solo usuarios autenticados pueden crear incidencias
    return crud.create_incidencia(db, incidencia_in)

@app.get("/me")
def quien_soy(current_user: dict = Depends(get_current_user)):
    # endpoint protegido para verificar token y mostrar info del usuario
    return {"username": current_user["username"]}
