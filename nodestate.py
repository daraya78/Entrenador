from datetime import datetime
from typing import Optional


class NodeState:
    """
    NodeState representa el ESTADO de una competencia para un usuario.

    Guarda resultados de evaluación retrospectiva.
    No contiene lógica ni conocimiento del nodo.
    """

    def __init__(
        self,
        id_nodo: str,
        nota: Optional[int] = None,
        timestamp: Optional[datetime] = None,
        evidencia: Optional[str] = None,
    ):
        self.id_nodo = id_nodo

        # Nota asignada tras la evaluación (1, 2 o 3).
        # None significa: aún no evaluado.
        self.nota = nota

        # Momento en que se asignó la nota.
        # None mientras no exista evaluación.
        self.timestamp = timestamp

        # Evidencia es una JUSTIFICACIÓN BREVE de la nota asignada.
        # No es la transcripción completa, solo un resumen explicativo.
        # Se usa para trazabilidad, explicabilidad y feedback.
        self.evidencia = evidencia

    def actualizar_nota(self, nota: int, evidencia: Optional[str] = None) -> None:
        """
        Actualiza la nota del nodo y registra evidencia mínima.

        evidencia:
        - Texto corto que explica por qué se asignó la nota.
        - Puede provenir de un LLM o de un evaluador humano.
        """
        self.nota = nota
        self.timestamp = datetime.now()
        self.evidencia = evidencia

    def tiene_nota(self) -> bool:
        """
        Indica si el nodo ya fue evaluado.
        """
        return self.nota is not None
