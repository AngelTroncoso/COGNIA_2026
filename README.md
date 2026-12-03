# 🧠 COGNIA — Sistema Multi-Agente para Pensamiento Estratégico

Cognia es un sistema de 7 agentes cognitivos especializados que analizan cualquier decisión, proyecto o dilema desde perspectivas complementarias.

## Agentes

| Agente | Función |
|--------|---------|
| ❓ Cuestionador | Desmonta supuestos e identifica lo que falta |
| ⚖️ Abogado del Diablo | Argumenta en contra con rigor |
| 💡 Generador | Produce alternativas sin filtros |
| 📊 Analista | Evalúa consecuencias y costo-beneficio |
| 🌍 Analista de Entorno | Mapea stakeholders y fuerzas externas |
| 🔮 Prospectivista | Proyecta escenarios futuros |
| ✅ Sintetizador | Integra todo en una recomendación accionable |

## Deploy en Render

### Variables de entorno requeridas

| Variable | Descripción |
|----------|-------------|
| `GOOGLE_API_KEY` | API key de Google AI Studio |

### Configuración en Render
- **Runtime:** Python 3
- **Build Command:** `pip install -r requirements.txt`
- **Start Command:** `gunicorn main:app -w 1 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:$PORT`
- **Plan:** Free

## Obtener la API Key de Google

1. Ve a [aistudio.google.com](https://aistudio.google.com)
2. Inicia sesión con tu cuenta Google
3. Clic en **Get API Key**
4. Copia la key y agrégala como variable de entorno en Render

## Uso local

```bash
git clone https://github.com/AngelTroncoso/COGNIA_2026.git
cd COGNIA_2026
pip install -r requirements.txt
export GOOGLE_API_KEY=tu_api_key_aqui
python main.py
```

Abre `http://localhost:8000` en tu navegador.
