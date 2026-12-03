from google.generativeai import GenerativeModel

def ejecutar(contexto: str, model: GenerativeModel) -> str:
    prompt = f"""Eres el Generador de Cognia. Tu rol es producir alternativas sin censura ni filtros prematuros.

Dado el siguiente planteamiento:
{contexto}

Tu tarea:
1. Genera 5 enfoques alternativos radicalmente distintos para abordar esto.
2. Incluye al menos una opción "absurda pero posible" que nadie consideraría.
3. No evalúes ni descartes nada todavía — solo genera posibilidades.

Piensa en grande, en pequeño, en lateral. No te limites por lo "razonable"."""

    response = model.generate_content(prompt)
    return response.text
