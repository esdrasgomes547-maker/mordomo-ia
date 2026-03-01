from fastapi import FastAPI
from pydantic import BaseModel
import os
import requests
from dotenv import load_dotenv
load_dotenv()
app = FastAPI(
    title="Mordomo IA",
    description="API do seu assistente pessoal inteligente (em português) usando Hugging Face",
    version="3.0"
)

HF_TOKEN = os.getenv("HF_TOKEN")
if not HF_TOKEN:
    raise RuntimeError("HF_TOKEN não encontrado nas variáveis de ambiente.")

# Modelo inicial (pode trocar depois)
HF_MODEL = "google/flan-t5-base"
HF_API_URL = f"https://api-inference.huggingface.co/models/{HF_MODEL}"
HF_HEADERS = {"Authorization": f"Bearer {HF_TOKEN}"}

class Pergunta(BaseModel):
    texto: str

@app.get("/")
def inicio():
    return {"mensagem": "Mordomo IA (Hugging Face) ativo e funcionando!"}

@app.post("/perguntar")
def perguntar(dados: Pergunta):
    texto = dados.texto.strip()
    if not texto:
        return {"resposta": "Escreva uma pergunta para eu poder te ajudar."}

    # Instrução para manter em português e objetivo
    prompt = (
        "Responda em português claro e objetivo.\n"
        f"Pergunta: {texto}\n"
        "Resposta:"
    )

    try:
        resp = requests.post(
            HF_API_URL,
            headers=HF_HEADERS,
            json={"inputs": prompt},
            timeout=60
        )
        data = resp.json()

        # Tratamento de erros comuns da HF
        if isinstance(data, dict) and data.get("error"):
            return {
                "erro": "Hugging Face retornou erro",
                "detalhe": data.get("error")
            }

        # flan-t5 geralmente retorna lista de dicts com generated_text
        if isinstance(data, list) and len(data) > 0 and isinstance(data[0], dict):
            generated = data[0].get("generated_text")
            if generated:
                # Alguns modelos devolvem o prompt + resposta; vamos limpar se necessário
                resposta = generated.replace(prompt, "").strip()
                return {"resposta": resposta or generated.strip()}

        return {"resposta": str(data)}

    except requests.exceptions.RequestException as e:
        return {"erro": "Falha na requisição para Hugging Face", "detalhe": str(e)}