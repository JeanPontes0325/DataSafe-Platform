
from fastapi import FastAPI

app = FastAPI(
    title="DataSafe Platform",
    description="Plataforma de segurança e proteção de dados",
    version="0.1.0"
)

@app.get("/")
def inicio():
    return {
        "projeto": "DataSafe Platform",
        "status": "Em desenvolvimento",
        "mensagem": "API iniciada com sucesso!"
    }

@app.get("/health")
def verificar_saude():
    return {
        "status": "healthy"
    }
