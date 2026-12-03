# 🧠 COGNIA — Sistema Multi-Agente para Pensamiento Estratégico

<div align="center">

![COGNIA Banner](https://img.shields.io/badge/COGNIA-Multi--Agent%20AI-blueviolet?style=for-the-badge&logo=brain&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.11-blue?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.111-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Gemini](https://img.shields.io/badge/Gemini-3.5%20Flash%20Lite-4285F4?style=for-the-badge&logo=google&logoColor=white)
![Render](https://img.shields.io/badge/Deploy-Render-46E3B7?style=for-the-badge&logo=render&logoColor=white)

**Cognia amplifica tu capacidad de pensar con claridad en decisiones de alto impacto.**  
7 agentes cognitivos especializados analizan cualquier proyecto o dilema desde perspectivas que tu mente sola no puede cubrir simultáneamente.

[🚀 Ver en vivo](https://cognia-2026.onrender.com) · [📋 Reportar un bug](https://github.com/AngelTroncoso/COGNIA_2026/issues)

</div>

---

## ¿Qué es COGNIA?

COGNIA es una plataforma de pensamiento estratégico aumentado. Cuando te enfrentas a una decisión compleja — lanzar un producto, cambiar de modelo de negocio, tomar una decisión de alto riesgo — Cognia activa 7 modos de pensamiento en paralelo y sintetiza el análisis en una recomendación accionable.

No reemplaza tu juicio. Lo hace más robusto.

---

## 🤖 Los 7 Agentes Cognitivos

| Agente | Rol | Qué produce |
|--------|-----|-------------|
| ❓ **Cuestionador** | Desmonta supuestos | Las preguntas que nadie está haciendo |
| ⚖️ **Abogado del Diablo** | Argumenta en contra | Riesgos reales y fallas del plan |
| 💡 **Generador** | Expande posibilidades | Alternativas radicales sin filtro |
| 📊 **Analista** | Evalúa con lógica | Consecuencias de 1°, 2° y 3° orden |
| 🌍 **Analista de Entorno** | Mapea el contexto | Stakeholders, fuerzas externas, restricciones |
| 🔮 **Prospectivista** | Proyecta el futuro | Escenarios optimista, realista y pesimista |
| ✅ **Sintetizador** | Integra todo | Recomendación concreta y próximo paso |

---

## ✨ Características

- **Análisis en tiempo real** — Barra de progreso con cada agente apareciendo conforme termina
- **1 sola llamada a la API** — Arquitectura eficiente que respeta los límites del plan gratuito
- **UI futurista** — Diseño dark con partículas animadas, glassmorphism y efectos neón
- **Totalmente responsivo** — Funciona en móvil, tablet y escritorio
- **Sin memoria persistente** — Cada sesión es independiente, sin almacenamiento de datos
- **Deploy en un click** — Configurado para Render con `render.yaml`

---

## 🛠️ Stack Tecnológico

```
Backend     FastAPI + Python 3.11
Streaming   Server-Sent Events (SSE)
LLM         Google Gemini 3.5 Flash Lite (via google-generativeai)
Frontend    HTML5 + CSS3 + JavaScript vanilla
Deploy      Render (Web Service)
```

---

## 🚀 Deploy en Render

### Variables de entorno requeridas

| Variable | Descripción | Dónde obtenerla |
|----------|-------------|-----------------|
| `GOOGLE_API_KEY` | API key de Google AI Studio | [aistudio.google.com](https://aistudio.google.com) → Get API Key |

### Configuración del servicio

| Campo | Valor |
|-------|-------|
| **Runtime** | Python 3 |
| **Build Command** | `pip install -r requirements.txt` |
| **Start Command** | `gunicorn main:app -w 1 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:$PORT --timeout 300` |
| **Plan** | Free |

---

## 💻 Desarrollo local

```bash
# 1. Clonar el repositorio
git clone https://github.com/AngelTroncoso/COGNIA_2026.git
cd COGNIA_2026

# 2. Instalar dependencias
pip install -r requirements.txt

# 3. Configurar API key
export GOOGLE_API_KEY=tu_api_key_aqui   # Linux/Mac
set GOOGLE_API_KEY=tu_api_key_aqui      # Windows

# 4. Iniciar servidor
python main.py

# 5. Abrir en el navegador
# http://localhost:8000
```

---

## 📁 Estructura del Proyecto

```
COGNIA_2026/
├── main.py                 # Backend FastAPI + lógica SSE
├── agents/
│   ├── __init__.py
│   ├── cuestionador.py
│   ├── abogado_diablo.py
│   ├── generador.py
│   ├── analista.py
│   ├── analista_entorno.py
│   ├── prospectivista.py
│   └── sintetizador.py
├── static/
│   └── index.html          # Frontend completo (SPA)
├── requirements.txt
├── render.yaml             # Configuración de deploy
├── .python-version         # Python 3.11.9
└── README.md
```

---

## ⚠️ Límites del Plan Gratuito

COGNIA usa la capa gratuita de Google AI Studio. Ten en cuenta:

| Límite | Valor |
|--------|-------|
| Requests por minuto | 5 |
| Requests por día | 25 |
| Tokens por minuto | 32,000 |

Cognia hace **1 sola llamada** por análisis, optimizando el uso del cupo disponible.

Para uso intensivo sin límites, activa facturación en [Google AI Studio](https://aistudio.google.com) — el costo es de centavos por análisis.

---

## 📄 Licencia

MIT © 2026 [Angel Troncoso](https://github.com/AngelTroncoso)
