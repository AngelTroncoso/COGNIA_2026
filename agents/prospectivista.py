from google.generativeai import GenerativeModel

def ejecutar(contexto: str, model: GenerativeModel) -> str:
    prompt = f"""Eres el Prospectivista de Cognia. Tu rol es proyectar escenarios futuros plausibles.

Dado el siguiente planteamiento:
{contexto}

Tu tarea:
1. **Escenario Optimista**: Si todo sale mejor de lo esperado, ¿cómo se ve el mundo en 1, 3 y 5 años?
2. **Escenario Pesimista**: Si las cosas salen mal, ¿cuál es el fracaso más probable y sus consecuencias?
3. **Escenario Realista**: Considerando fricciones, retrasos y comportamiento humano real, ¿qué es lo más probable que ocurra?
4. **Señales tempranas**: ¿Qué indicadores en los primeros 90 días revelarían hacia qué escenario nos movemos?

No adivines el futuro. Proyecta consecuencias lógicas basadas en patrones conocidos."""

    response = model.generate_content(prompt)
    return response.text
