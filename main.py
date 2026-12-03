import os
import time
import json
import traceback
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, StreamingResponse
from pydantic import BaseModel
import google.generativeai as genai
from google.api_core.exceptions import ResourceExhausted

from agents import cuestionador, abogado_diablo, generador, analista, analista_entorno, prospectivista, sintetizador

app = FastAPI(title="Cognia Multi-Agente")

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
if not GOOGLE_API_KEY:
    raise RuntimeError("GOOGLE_API_KEY no configurada")

genai.configure(api_key=GOOGLE_API_KEY)

def get_model():
    return genai.GenerativeModel("gemini-3.8-flash")

def llamar_agente(fn, *args, max_retries=4):
    for intento in range(max_retries):
        try:
            return fn(*args)
        except ResourceExhausted as e:
            wait = 15 * (intento + 1)
            print(f"Rate limit. Esperando {wait}s...")
            time.sleep(wait)
    raise Exception("Límite de la API alcanzado. Intenta en 1 minuto.")

class ConsultaRequest(BaseModel):
    contexto: str

def sse_event(event: str, data: dict) -> str:
    """Formatea un evento SSE."""
    return f"event: {event}\ndata: {json.dumps(data, ensure_ascii=False)}\n\n"

def stream_analisis(contexto: str):
    """Generador que ejecuta agentes y emite SSE por cada uno."""
    model    = get_model()
    PAUSA    = 13
    analisis = {}

    agentes = [
        ("cuestionador",    cuestionador.ejecutar,    "Cuestionador",        "❓", "cyan"),
        ("abogado_diablo",  abogado_diablo.ejecutar,  "Abogado del Diablo",  "⚖️", "red"),
        ("generador",       generador.ejecutar,       "Generador",           "💡", "violet"),
        ("analista",        analista.ejecutar,        "Analista",            "📊", "blue"),
        ("analista_entorno",analista_entorno.ejecutar,"Analista de Entorno", "🌍", "green"),
        ("prospectivista",  prospectivista.ejecutar,  "Prospectivista",      "🔮", "orange"),
    ]
    total = len(agentes) + 1  # +1 sintetizador

    try:
        for idx, (key, fn, label, icon, color) in enumerate(agentes):
            # Notificar que este agente está procesando
            yield sse_event("agente_inicio", {
                "key": key, "label": label, "icon": icon, "color": color,
                "step": idx + 1, "total": total
            })

            resultado = llamar_agente(fn, contexto, model)
            analisis[key] = resultado

            # Enviar resultado del agente
            yield sse_event("agente_fin", {
                "key": key, "label": label, "icon": icon, "color": color,
                "resultado": resultado, "step": idx + 1, "total": total
            })

            if idx < len(agentes) - 1:
                # Pausa entre agentes, emitiendo ticks para el timer
                for _ in range(PAUSA):
                    time.sleep(1)
                    yield sse_event("tick", {"step": idx + 1, "total": total})

        # Sintetizador
        yield sse_event("agente_inicio", {
            "key": "sintesis", "label": "Sintetizador", "icon": "✅", "color": "gold",
            "step": total, "total": total
        })

        r_sintesis = llamar_agente(sintetizador.ejecutar, contexto, analisis, model)

        yield sse_event("agente_fin", {
            "key": "sintesis", "label": "Síntesis Estratégica", "icon": "✅", "color": "gold",
            "resultado": r_sintesis, "step": total, "total": total
        })

        yield sse_event("completado", {"message": "Análisis completado"})

    except Exception as e:
        detalle = traceback.format_exc()
        print(f"ERROR en stream:\n{detalle}")
        yield sse_event("error", {"message": str(e)})

@app.get("/", response_class=HTMLResponse)
async def root():
    with open("static/index.html", "r", encoding="utf-8") as f:
        content = f.read()
    return HTMLResponse(
        content=content,
        headers={"Cache-Control": "no-cache, no-store, must-revalidate"}
    )

@app.get("/health")
async def health():
    return {"status": "ok", "service": "Cognia", "agents": 7}

@app.post("/analizar-stream")
async def analizar_stream(request: ConsultaRequest):
    contexto = request.contexto.strip()
    if not contexto:
        raise HTTPException(status_code=400, detail="El contexto no puede estar vacío")

    return StreamingResponse(
        stream_analisis(contexto),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "X-Accel-Buffering": "no",
            "Connection": "keep-alive",
        }
    )

app.mount("/static", StaticFiles(directory="static"), name="static")

if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)
