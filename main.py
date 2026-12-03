import os
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, JSONResponse
from pydantic import BaseModel
import google.generativeai as genai

from agents import cuestionador, abogado_diablo, generador, analista, analista_entorno, prospectivista, sintetizador

# Configuración
app = FastAPI(title="Cognia Multi-Agente")

# Configurar Google Gemini
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
if not GOOGLE_API_KEY:
    raise ValueError("⚠️ GOOGLE_API_KEY no configurada en las variables de entorno")

genai.configure(api_key=GOOGLE_API_KEY)
model = genai.GenerativeModel('gemini-1.5-flash')

# Modelos de datos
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

# Rutas
@app.get("/", response_class=HTMLResponse)
async def root():
    with open("static/index.html", "r", encoding="utf-8") as f:
        return f.read()

@app.get("/health")
async def health():
    return {"status": "ok", "service": "Cognia Multi-Agente"}

@app.post("/analizar", response_model=ConsultaResponse)
async def analizar(request: ConsultaRequest):
    try:
        contexto = request.contexto.strip()
        if not contexto:
            raise HTTPException(status_code=400, detail="El contexto no puede estar vacío")

        # Ejecutar agentes en secuencia
        resultado_cuestionador = cuestionador.ejecutar(contexto, model)
        resultado_abogado = abogado_diablo.ejecutar(contexto, model)
        resultado_generador = generador.ejecutar(contexto, model)
        resultado_analista = analista.ejecutar(contexto, model)
        resultado_entorno = analista_entorno.ejecutar(contexto, model)
        resultado_prospectivista = prospectivista.ejecutar(contexto, model)

        # El sintetizador recibe todos los análisis
        analisis = {
            "cuestionador": resultado_cuestionador,
            "abogado_diablo": resultado_abogado,
            "generador": resultado_generador,
            "analista": resultado_analista,
            "analista_entorno": resultado_entorno,
            "prospectivista": resultado_prospectivista
        }

        sintesis = sintetizador.ejecutar(contexto, analisis, model)

        return ConsultaResponse(
            cuestionador=resultado_cuestionador,
            abogado_diablo=resultado_abogado,
            generador=resultado_generador,
            analista=resultado_analista,
            analista_entorno=resultado_entorno,
            prospectivista=resultado_prospectivista,
            sintesis=sintesis
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al procesar: {str(e)}")

@app.get("/api/test")
async def test_api():
    """Endpoint de prueba para verificar que la API funciona"""
    return JSONResponse({
        "message": "API funcionando correctamente",
        "agents": [
            "Cuestionador",
            "Abogado del Diablo",
            "Generador",
            "Analista",
            "Analista de Entorno",
            "Prospectivista",
            "Sintetizador"
        ]
    })

# Montar archivos estáticos
app.mount("/static", StaticFiles(directory="static"), name="static")

if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)
