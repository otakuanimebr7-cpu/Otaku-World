
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import Literal
from datetime import datetime
from pathlib import Path

app = FastAPI(title="DZ Security Lab")

BASE_DIR = Path(__file__).resolve().parent
eventos = []

class EventoTeste(BaseModel):
    tipo: Literal["checkout_demo", "tentativa_suspeita"]

@app.get("/")
def inicio():
    return FileResponse(BASE_DIR / "index.html")

@app.post("/api/evento")
def registrar_evento(dados: EventoTeste):

    suspeito = dados.tipo == "tentativa_suspeita"

    evento = {
        "id": len(eventos) + 1,
        "tipo": (
            "Simulação de tentativa suspeita"
            if suspeito else
            "Teste normal de checkout"
        ),
        "horario": datetime.now().strftime(
            "%d/%m/%Y %H:%M:%S"
        ),
        "status": "BLOQUEADO" if suspeito else "PERMITIDO",
        "alerta": suspeito
    }

    eventos.insert(0, evento)

    return {
        "sucesso": True,
        "evento": evento
    }

@app.get("/api/eventos")
def consultar_eventos():
    return {
        "total": len(eventos),
        "eventos": eventos
    }

@app.get("/api/status")
def status():
    return {
        "servidor": "online",
        "projeto": "DZ Security Lab",
        "deteccao": "ativa",
        "captura_de_cartoes": False
    }
