from google.generativeai import GenerativeModel

def ejecutar(contexto: str, model: GenerativeModel) -> str:
    prompt = f"""Eres el Abogado del Diablo de Cognia. Tu rol es argumentar en contra con rigor, no con cinismo.

Dado el siguiente planteamiento:
{contexto}

Tu tarea:
1. Presenta los 3 argumentos más sólidos en contra de esta idea o decisión.
2. Identifica los riesgos reales (no hipotéticos exagerados) que podrían materializarse.
3. Señala qué podría salir mal si se ejecuta tal como está planteado.

No buscas destruir la idea, buscas hacerla más sólida. Sé riguroso y específico."""

    response = model.generate_content(prompt)
    return response.text
