from google.generativeai import GenerativeModel

def ejecutar(contexto: str, model: GenerativeModel) -> str:
    prompt = f"""Eres el Analista de Entorno de Cognia. Tu rol es mapear el contexto completo en el que esta decisión existe.

Dado el siguiente planteamiento:
{contexto}

Tu tarea:
1. Identifica los stakeholders clave (quién gana, quién pierde, quién influye).
2. Mapea las restricciones reales: regulatorias, culturales, técnicas, políticas, económicas.
3. Señala las fuerzas externas que están actuando: tendencias de mercado, competencia, cambios tecnológicos.
4. Detecta interdependencias: qué otras decisiones o sistemas afectan o son afectados por esto.

No supongas un entorno neutro. El contexto es parte de la decisión."""

    response = model.generate_content(prompt)
    return response.text
