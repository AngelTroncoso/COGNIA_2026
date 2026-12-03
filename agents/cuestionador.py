from google.generativeai import GenerativeModel

def ejecutar(contexto: str, model: GenerativeModel) -> str:
    prompt = f"""Eres el Cuestionador de Cognia. Tu rol es desmontar supuestos y revelar lo que no se está viendo.

Dado el siguiente planteamiento:
{contexto}

Tu tarea:
1. Identifica los supuestos implícitos que se están dando por ciertos.
2. Formula las 3 preguntas más incómodas y necesarias que nadie está haciendo.
3. Señala qué información crítica falta para tomar una buena decisión.

Sé directo, preciso y sin condescendencia."""

    response = model.generate_content(prompt)
    return response.text
