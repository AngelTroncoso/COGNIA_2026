import os
import json
import time
import traceback
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, StreamingResponse
from pydantic import BaseModel
import google.generativeai as genai
from google.api_core.exceptions import ResourceExhausted

app = FastAPI(title="Cognia Multi-Agente")

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
if not GOOGLE_API_KEY:
    raise RuntimeError("GOOGLE_API_KEY no configurada")

genai.configure(api_key=GOOGLE_API_KEY)

def get_model():
    return genai.GenerativeModel("gemini-3.8-flash")

def llamar_con_retry(model, prompt, max_retries=4):
    for intento in range(max_retries):
        try:
            return model.generate_content(prompt)
        except ResourceExhausted:
            wait = 20 * (intento + 1)
            print(f"Rate limit. Esperando {wait}s (intento {intento+1})...")
            time.sleep(wait)
    raise Exception("Límite de API alcanzado. Espera 1 minuto e intenta de nuevo.")

PROMPT_COGNIA = """Eres COGNIA, un sistema de análisis estratégico multi-perspectiva. Analiza el siguiente planteamiento desde 7 ángulos cognitivos distintos.

PLANTEAMIENTO:
{contexto}

Responde en formato JSON estricto con exactamente estas 7 claves. Cada valor debe ser un texto detallado de al menos 200 palabras:

{{
  "cuestionador": "...",
  "abogado_diablo": "...",
  "generador": "...",
  "analista": "...",
  "analista_entorno": "...",
  "prospectivista": "...",
  "sintesis": "..."
}}

INSTRUCCIONES POR AGENTE:
- cuestionador: Desmonta supuestos implícitos. Formula las 3 preguntas más incómodas y necesarias. Señala qué información crítica falta.
- abogado_diablo: Presenta los 3 argumentos más sólidos en contra. Identifica riesgos reales que podrían materializarse. Señala qué podría salir mal.
- generador: Genera 5 enfoques alternativos radicalmente distintos. Incluye al menos una opción "absurda pero posible". No evalúes, solo genera posibilidades.
- analista: Desglosa consecuencias de primer, segundo y tercer orden. Evalúa costo-beneficio objetivamente. Identifica métricas clave a seguir.
- analista_entorno: Identifica stakeholders clave (quién gana, pierde, influye). Mapea restricciones reales. Señala fuerzas externas actuando. Detecta interdependencias.
- prospectivista: Escenario Optimista (1, 3 y 5 años). Escenario Pesimista (fracaso más probable). Escenario Realista (lo más probable). Señales tempranas en 90 días.
- sintesis: Identifica 3 puntos de convergencia entre todos los análisis. Señala tensiones irresueltas. Genera recomendación de acción concreta: qué hacer, qué no hacer, qué vigilar. Define el próximo paso con criterio de éxito claro.

Responde SOLO con el JSON, sin texto adicional antes o después."""

class ConsultaRequest(BaseModel):
    contexto: str

def sse(event: str, data: dict) -> str:
    return f"event: {event}\ndata: {json.dumps(data, ensure_ascii=False)}\n\n"

AGENTES_ORDEN = [
    ("cuestionador",     "Cuestionador",        "❓", "cyan"),
    ("abogado_diablo",   "Abogado del Diablo",  "⚖️", "red"),
    ("generador",        "Generador",           "💡", "violet"),
    ("analista",         "Analista",            "📊", "blue"),
    ("analista_entorno", "Analista de Entorno", "🌍", "green"),
    ("prospectivista",   "Prospectivista",      "🔮", "orange"),
    ("sintesis",         "Síntesis Estratégica","✅", "gold"),
]

def stream_analisis(contexto: str):
    total = len(AGENTES_ORDEN)
    model = get_model()

    # Paso 1: notificar que está procesando
    yield sse("procesando", {"message": "Enviando consulta a Gemini..."})

    try:
        prompt = PROMPT_COGNIA.format(contexto=contexto)
        response = llamar_con_retry(model, prompt)
        texto = response.text.strip()

        # Limpiar markdown si Gemini lo devuelve con ```json
        if texto.startswith("```"):
            texto = texto.split("```")[1]
            if texto.startswith("json"):
                texto = texto[4:]
        texto = texto.strip()

        data = json.loads(texto)

    except json.JSONDecodeError as e:
        yield sse("error", {"message": f"Error al parsear respuesta: {str(e)}"})
        return
    except Exception as e:
        detalle = traceback.format_exc()
        print(f"ERROR:\n{detalle}")
        yield sse("error", {"message": str(e)})
        return

    # Paso 2: emitir cada agente con pequeña pausa para efecto visual
    for idx, (key, label, icon, color) in enumerate(AGENTES_ORDEN):
        yield sse("agente_inicio", {
            "key": key, "label": label, "icon": icon, "color": color,
            "step": idx + 1, "total": total
        })
        time.sleep(0.8)  # pausa visual breve

        resultado = data.get(key, "Sin respuesta para este agente.")
        yield sse("agente_fin", {
            "key": key, "label": label, "icon": icon, "color": color,
            "resultado": resultado, "step": idx + 1, "total": total
        })
        time.sleep(0.3)

    yield sse("completado", {"message": "Análisis completado"})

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
