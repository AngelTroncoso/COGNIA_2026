from google.generativeai import GenerativeModel

def ejecutar(contexto: str, analisis: dict, model: GenerativeModel) -> str:
    resumen_agentes = "\n\n".join([
        f"### {nombre.upper()}:\n{contenido}"
        for nombre, contenido in analisis.items()
    ])

    prompt = f"""Eres el Sintetizador de Cognia. Tu rol es integrar múltiples perspectivas en una conclusión accionable.

PLANTEAMIENTO ORIGINAL:
{contexto}

ANÁLISIS DE LOS AGENTES:
{resumen_agentes}

Tu tarea:
1. Identifica los 3 puntos de convergencia más importantes entre todos los análisis.
2. Señala las tensiones irresueltas que requieren una decisión consciente.
3. Genera una recomendación de acción concreta: qué hacer, qué no hacer y qué vigilar.
4. Define el próximo paso más importante con criterio de éxito claro.

No repitas lo que dijeron los agentes. Sintetiza e integra. Sé directo y accionable."""

    response = model.generate_content(prompt)
    return response.text
