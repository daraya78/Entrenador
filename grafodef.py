from typing import Dict, List
from nodedef import NodeDef


class GrafoDef:
    """
    GrafoDef representa la DEFINICIÓN del grafo de competencias.

    - Contiene la definición de los nodos (NodeDef)
    - Contiene las relaciones de prerequisitos entre nodos
    - NO guarda estado, notas ni información de usuarios
    """

    def __init__(self, id_grafo: str):
        """
        Parámetros
        ----------
        id_grafo : str
            Identificador del grafo (útil para versionado).
        """
        self.id_grafo = id_grafo

        # Diccionario de nodos:
        # clave   -> id_nodo
        # valor   -> NodeDef
        self.nodos: Dict[str, NodeDef] = {}

        # Diccionario de prerequisitos:
        # clave   -> id_nodo
        # valor   -> lista de id_nodo que son requisitos
        #
        # Esta es la ÚNICA fuente de verdad sobre las relaciones del grafo.
        self.prereq: Dict[str, List[str]] = {}

    # =========================
    # Métodos de construcción
    # =========================

    def agregar_nodo(self, nodo: NodeDef) -> None:
        """
        Agrega un nodo al grafo.
        Inicializa su lista de prerequisitos si no existe.
        """
        self.nodos[nodo.id_nodo] = nodo
        self.prereq.setdefault(nodo.id_nodo, [])

    def agregar_prerequisito(self, id_nodo: str, id_prereq: str) -> None:
        """
        Declara que id_prereq es requisito de id_nodo.
        """
        if id_nodo not in self.nodos:
            raise ValueError(f"Nodo '{id_nodo}' no existe en el grafo")

        if id_prereq not in self.nodos:
            raise ValueError(f"Prerequisito '{id_prereq}' no existe en el grafo")

        self.prereq.setdefault(id_nodo, []).append(id_prereq)

    # =========================
    # Métodos de consulta
    # =========================

    def get_nodo(self, id_nodo: str) -> NodeDef:
        """
        Retorna la definición del nodo.
        """
        return self.nodos[id_nodo]

    def get_prerequisitos(self, id_nodo: str) -> List[str]:
        """
        Retorna la lista de prerequisitos de un nodo.
        """
        return self.prereq.get(id_nodo, [])

    def todos_los_nodos(self) -> List[str]:
        """
        Retorna la lista de ids de todos los nodos del grafo.
        """
        return list(self.nodos.keys())
