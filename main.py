import os
import time
import traceback
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, JSONResponse
from pydantic import BaseModel
import google.generativeai as genai
from google.api_core.exceptions import ResourceExhausted

from agents import cuestionador, abogado_diablo, generador, analista, analista_entorno, prospectivista, sintetizador

# ── App ──────────────────────────────────────────────────────────
app = FastAPI(title="Cognia Multi-Agente")

# ── Gemini ───────────────────────────────────────────────────────
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
if not GOOGLE_API_KEY:
    raise RuntimeError("GOOGLE_API_KEY no está configurada en las variables de entorno")

genai.configure(api_key=GOOGLE_API_KEY)

def get_model():
    return genai.GenerativeModel("gemini-3.8-flash")

def llamar_agente(fn, *args, max_retries=3):
    """Llama a un agente con reintento automático si hay rate limit."""
    for intento in range(max_retries):
        try:
            return fn(*args)
        except ResourceExhausted:
            wait = 15 * (intento + 1)  # 15s, 30s, 45s
            print(f"Rate limit alcanzado. Esperando {wait}s antes de reintentar...")
            time.sleep(wait)
    raise HTTPException(status_code=429, detail="Límite de la API de Google alcanzado. Espera un minuto e intenta de nuevo.")

# ── Schemas ──────────────────────────────────────────────────────
class ConsultaRequest(BaseModel):
    contexto: str

class ConsultaResponse(BaseModel):
    cuestionador: str
    abogado_diablo: str
    generador: str
    analista: str
    analista_entorno: str
    prospectivista: str
    sintesis: str

# ── Rutas ────────────────────────────────────────────────────────
@app.get("/", response_class=HTMLResponse)
async def root():
    with open("static/index.html", "r", encoding="utf-8") as f:
        return f.read()

@app.get("/health")
async def health():
    return {"status": "ok", "service": "Cognia", "agents": 7}

@app.get("/debug")
async def debug():
    """Diagnóstico: verifica API key y conexión con Gemini"""
    key = os.getenv("GOOGLE_API_KEY", "")
    if not key:
        return {"error": "GOOGLE_API_KEY no encontrada", "key_present": False}
    try:
        m = get_model()
        resp = m.generate_content("Di solo: OK")
        return {
            "key_present": True,
            "key_prefix": key[:8] + "...",
            "gemini_response": resp.text,
            "status": "todo OK"
        }
    except Exception as e:
        return {
            "key_present": True,
            "key_prefix": key[:8] + "...",
            "gemini_error": str(e),
            "status": "error al llamar Gemini"
        }

@app.post("/analizar", response_model=ConsultaResponse)
async def analizar(request: ConsultaRequest):
    contexto = request.contexto.strip()
    if not contexto:
        raise HTTPException(status_code=400, detail="El contexto no puede estar vacío")

    model = get_model()

    try:
        PAUSA = 13  # segundos entre agentes para respetar límite de 5 req/min

        r_cuestionador   = llamar_agente(cuestionador.ejecutar, contexto, model)
        time.sleep(PAUSA)
        r_abogado        = llamar_agente(abogado_diablo.ejecutar, contexto, model)
        time.sleep(PAUSA)
        r_generador      = llamar_agente(generador.ejecutar, contexto, model)
        time.sleep(PAUSA)
        r_analista       = llamar_agente(analista.ejecutar, contexto, model)
        time.sleep(PAUSA)
        r_entorno        = llamar_agente(analista_entorno.ejecutar, contexto, model)
        time.sleep(PAUSA)
        r_prospectivista = llamar_agente(prospectivista.ejecutar, contexto, model)
        time.sleep(PAUSA)

        analisis = {
            "cuestionador":     r_cuestionador,
            "abogado_diablo":   r_abogado,
            "generador":        r_generador,
            "analista":         r_analista,
            "analista_entorno": r_entorno,
            "prospectivista":   r_prospectivista,
        }

        r_sintesis = llamar_agente(sintetizador.ejecutar, contexto, analisis, model)

        return ConsultaResponse(
            cuestionador=r_cuestionador,
            abogado_diablo=r_abogado,
            generador=r_generador,
            analista=r_analista,
            analista_entorno=r_entorno,
            prospectivista=r_prospectivista,
            sintesis=r_sintesis,
        )

    except Exception as e:
        detalle = traceback.format_exc()
        print(f"ERROR en /analizar:\n{detalle}")
        raise HTTPException(status_code=500, detail=str(e))

# ── Estáticos (al final para no interceptar rutas) ───────────────
app.mount("/static", StaticFiles(directory="static"), name="static")

if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)
