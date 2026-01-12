import json
from nodestate import NodeState
from quest_gpt import quest_gpt


class EvaluadorLLMv1:
    """
    Evaluador basado en LLM.

    Recorre cada nodo del GrafoDef y evalúa la transcripción completa
    usando el prompt definido en cada NodeDef.

    Devuelve un snapshot (dict id_nodo -> NodeState).
    """

    def evaluar(self, grafo_def, transcript: str) -> dict[str, NodeState]:
        """
        Parámetros
        ----------
        grafo_def : GrafoDef
            Definición del grafo de competencias.
        transcript : str
            Transcripción completa de la entrevista.

        Retorna
        -------
        snapshot : dict[str, NodeState]
            Estado evaluado del grafo para esta entrevista.
        """
        snapshot: dict[str, NodeState] = {}

        for id_nodo, nodo_def in grafo_def.nodos.items():
            prompt = self._construir_prompt(nodo_def, transcript)

            salida = quest_gpt(prompt)

            try:
                data = json.loads(salida)
                nota = int(data["nota"])
                evidencia = data["evidencia"]
            except Exception as e:
                raise ValueError(
                    f"Error al parsear salida del LLM para nodo {id_nodo}: {salida}"
                ) from e

            nodo_state = NodeState(id_nodo)
            nodo_state.actualizar_nota(nota, evidencia)

            snapshot[id_nodo] = nodo_state

        return snapshot

    def _construir_prompt(self, nodo_def, transcript: str) -> str:
        """
        Construye el prompt de evaluación para un nodo específico.
        """
        return f"""
Eres un evaluador experto en entrevistas laborales.

Contexto general:
- Estás evaluando una entrevista completa.
- Debes asignar una nota en una escala de 1 a 3.
- Debes justificar brevemente la nota con evidencia textual.
- Responde EXCLUSIVAMENTE en JSON válido.

Formato de salida obligatorio:
{{
  "nota": 1 | 2 | 3,
  "evidencia": "justificación breve"
}}

Evaluación de la competencia:
Nombre: {nodo_def.nombre}
Descripción: {nodo_def.descripcion}

Instrucciones específicas:
{nodo_def.get_prompt_evaluacion()}

Descripciones de la escala:
{nodo_def.proc_evaluacion["descripcion_por_nota"]}

Transcripción completa de la entrevista:
\"\"\"
{transcript}
\"\"\"
"""
