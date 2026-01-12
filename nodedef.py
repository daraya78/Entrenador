from typing import Dict


class NodeDef:
    """
    Definición de una competencia.
    Declara cómo evaluar y cómo intervenir.
    No guarda estado ni notas.
    """

    def __init__(
        self,
        id_nodo: str,
        nombre: str,
        descripcion: str,
        proc_evaluacion: Dict,
        proc_intervencion: Dict,
        peso: int = 3
    ):
        self.id_nodo = id_nodo
        self.nombre = nombre
        self.descripcion = descripcion
        self.proc_evaluacion = proc_evaluacion
        self.proc_intervencion = proc_intervencion
        self.peso = peso

        self._validar_proc_evaluacion()
        self._validar_proc_intervencion()

    def get_prompt_evaluacion(self) -> str:
        return self.proc_evaluacion.get("prompt", "")

    def get_prompt_intervencion(self, nota: int) -> str:
        return self.proc_intervencion.get("prompt_por_nota", {}).get(nota, "")

    def describe_nota(self, nota: int) -> str:
        return self.proc_evaluacion.get("descripcion_por_nota", {}).get(nota, "")

    def _validar_proc_evaluacion(self) -> None:
        if "escala" not in self.proc_evaluacion:
            raise ValueError("proc_evaluacion debe definir 'escala'")
        if "descripcion_por_nota" not in self.proc_evaluacion:
            raise ValueError("proc_evaluacion debe definir 'descripcion_por_nota'")

    def _validar_proc_intervencion(self) -> None:
        if "prompt_por_nota" not in self.proc_intervencion:
            raise ValueError("proc_intervencion debe definir 'prompt_por_nota'")
