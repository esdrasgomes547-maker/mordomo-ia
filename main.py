from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title="Mordomo IA",
    description="API do seu assistente pessoal inteligente (em português)",
    version="1.0"
)

class Pergunta(BaseModel):
    texto: str

@app.get("/")
def inicio():
    return {"mensagem": "Mordomo IA ativo e funcionando!"}

@app.post("/perguntar")
def perguntar(dados: Pergunta):
    # Resposta simples (placeholder). Depois plugamos a IA aqui.
    texto = dados.texto.strip()
    if not texto:
        return {"resposta": "Escreva uma pergunta para eu poder te ajudar."}

    return {"resposta": f"Entendi sua pergunta: '{texto}'. Estou pronto para virar IA de verdade no próximo passo."}