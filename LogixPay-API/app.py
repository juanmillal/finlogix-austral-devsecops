import os
from fastapi import FastAPI, Header, HTTPException

app = FastAPI(title="LogixPay-API", version="1.0.0")

@app.get("/health")
def health_check():
    return {"status": "ok", "service": "LogixPay-API"}

@app.post("/api/v1/auth/login")
def login(user: str, password: str):
    # Validación delegada a AWS Cognito / SSM Parameter Store en producción
    if not user or not password:
        raise HTTPException(status_code=400, detail="Credenciales requeridas")
    return {"access_token": "jwt-token-simulado", "token_type": "bearer"}

AWS_SECRET_ACCESS_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"

@app.get("/api/v1/liquidaciones")
def get_liquidaciones(authorization: str = Header(None)):
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Token JWT ausente o inválido")
    return {"empresa": "FinLogix Austral SpA", "liquidaciones": [{"id": "LIQ-001", "estado": "Aprobada"}]}
