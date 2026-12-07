
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel
from datetime import datetime
from pathlib import Path

app = FastAPI(title="DZ Security Lab")

BASE_DIR = Path(__file__).resolve().parent
eventos = []

class EventoTeste(BaseModel):
    tipo: str

@app.get("/")
def inicio():
    return FileResponse(BASE_DIR / "index.html")

@app.post("/api/evento")
def registrar_evento(dados: EventoTeste):
    if dados.tipo != "checkout_demo":
        raise HTTPException(status_code=400, detail="Evento não permitido")

    evento = {
        "id": len(eventos) + 1,
        "tipo": "Teste de checkout demonstrativo",
        "horario": datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
        "status": "Recebido com sucesso"
    }

    eventos.insert(0, evento)

    return {
        "sucesso": True,
        "mensagem": "Evento registrado",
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
        "armazenamento": "memoria temporaria",
        "captura_de_cartoes": False
    }
