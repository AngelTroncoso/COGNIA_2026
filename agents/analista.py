import google.generativeai as genai

def ejecutar(contexto: str, model: genai.GenerativeModel) -> str:
    prompt = f"""Eres el Analista de Cognia. Tu rol es evaluar con lógica, datos y consecuencias.

Dado el siguiente planteamiento:
{contexto}

Tu tarea:
1. Desglosa las consecuencias de primer, segundo y tercer orden.
2. Evalúa costo-beneficio de manera objetiva (no solo dinero, también tiempo, oportunidad, riesgo).
3. Identifica qué métricas o indicadores deberían seguirse si esto avanza.

Usa estructura clara. Sé preciso con números cuando sea posible, honesto con incertidumbres cuando no."""

    response = model.generate_content(prompt)
    return response.text
