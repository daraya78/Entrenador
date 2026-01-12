from typing import List


class PrioridadesAprendizaje:
    """
    Decide en qué competencias enfocarse, considerando:
    - nota actual
    - prerequisitos
    - peso pedagógico del nodo

    No excluye nodos con nota alta.
    Respeta bloqueo por prerequisitos.
    """

    def seleccionar(
        self,
        grafo_def,
        grafo_state,
        umbral: int = 2,
    ) -> List[str]:
        """
        Retorna una lista ordenada de id_nodo, desde mayor a menor prioridad.
        """

        prioridades = []

        for id_nodo, nodo_def in grafo_def.nodos.items():

            # --- 1. Verificar prerequisitos ---
            prereqs = grafo_def.get_prerequisitos(id_nodo)

            prereqs_ok = True
            for r in prereqs:
                nodo_r_state = grafo_state.nodos.get(r)
                if nodo_r_state is None or nodo_r_state.nota < umbral:
                    prereqs_ok = False
                    break

            if not prereqs_ok:
                continue  # nodo bloqueado por prerequisitos

            # --- 2. Obtener nota actual ---
            nodo_state = grafo_state.nodos.get(id_nodo)

            if nodo_state is None or nodo_state.nota is None:
                # si no hay nota, se asume máxima prioridad
                nota = 1
            else:
                nota = nodo_state.nota

            # --- 3. Calcular prioridad ---
            # escala 1–3 → factor inverso
            # nota 1 -> 3, nota 2 -> 2, nota 3 -> 1
            factor_nota = (4 - nota)

            prioridad = nodo_def.peso * factor_nota

            prioridades.append((id_nodo, prioridad))

        # --- 4. Ordenar por prioridad descendente ---
        prioridades.sort(key=lambda x: x[1], reverse=True)

        # --- 5. Retornar solo ids ---
        return [id_nodo for id_nodo, _ in prioridades]
