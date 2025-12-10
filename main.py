from fastapi import FastAPI
from pydantic import BaseModel
import requests

app = FastAPI()

# Link do Power Automate (iremos pegar depois)
POWER_AUTOMATE_URL = "COLE_AQUI"

class LogItem(BaseModel):
    sistema: str
    data: str
    hora: str
    conteudo: str

@app.post("/enviar-log")
def enviar_log(item: LogItem):
    # Envia para o Power Automate
    resp = requests.post(POWER_AUTOMATE_URL, json=item.dict())

    return {
        "status": "ok",
        "power_automate_status": resp.status_code
    }
