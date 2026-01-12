from datetime import datetime
from typing import Dict
from nodestate import NodeState


class GrafoSnapshot:
    def __init__(self):
        self.timestamp = datetime.now()
        self.nodos: Dict[str, NodeState] = {}




from typing import List


class GrafoState:
    """
    Estado completo de un joven a lo largo del tiempo.
    """

    def __init__(self, id_usuario: str):
        self.id_usuario = id_usuario
        self.snapshots: List[GrafoSnapshot] = []

    def agregar_snapshot(self, snapshot: GrafoSnapshot) -> None:
        self.snapshots.append(snapshot)

    def ultimo_snapshot(self) -> GrafoSnapshot | None:
        if not self.snapshots:
            return None
        return self.snapshots[-1]



from typing import Dict


class GrafoStateSet:
    """
    Colección de estados de múltiples jóvenes.
    """

    def __init__(self):
        self.estados: Dict[str, GrafoState] = {}

    def get_or_create(self, id_usuario: str) -> GrafoState:
        if id_usuario not in self.estados:
            self.estados[id_usuario] = GrafoState(id_usuario)
        return self.estados[id_usuario]
