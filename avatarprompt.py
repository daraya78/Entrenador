class AvatarPrompt:
    """
    Construye el prompt final para el avatar, combinando un prompt base
    con bloques de intervención por competencia, en el orden ya definido
    por el módulo de prioridades (no por el LLM).
    """

    def construir_prompt(
        self,
        grafo_def,
        grafo_state,
        nodos_prioritarios,
        prompt_base: str
    ) -> str:
        """
        Retorna un prompt único para el avatar.
        """

        bloques_intervencion = []

        for id_nodo in nodos_prioritarios:
            nodo_def = grafo_def.nodos[id_nodo]
            nodo_state = grafo_state.nodos.get(id_nodo)

            # Si no hay nota, se asume nivel básico (nota = 1)
            nota = nodo_state.nota if nodo_state and nodo_state.nota else 1

            prompt_intervencion = nodo_def.proc_intervencion["prompt_por_nota"].get(nota, "")

            bloque = f"""
Competencia: {nodo_def.nombre}
Objetivo: {nodo_def.descripcion}

Instrucciones:
{prompt_intervencion}
"""
            bloques_intervencion.append(bloque)

        prompt_final = f"""
{prompt_base}

{''.join(bloques_intervencion)}
"""

        return prompt_final
