class Entrenador:
    """
    Punto único de entrada al sistema de aprendizaje personalizado.

    Orquesta ciclos de diagnóstico y entrenamiento adaptativo
    sobre un grafo de competencias, utilizando componentes
    previamente definidos e inyectados.
    """

    def __init__(
        self,
        grafo_def,
        evaluador,
        prioridades_aprendizaje,
        avatar_prompt,
        selector_prompt_base,
        grafostateset
    ):
        """
        Parámetros del constructor
        --------------------------
        grafo_def : GrafoDef
            Definición global del grafo de competencias.
            Contiene:
            - nodos (NodeDef)
            - prerequisitos entre nodos
            - pesos de importancia
            Es la fuente de verdad de *qué* competencias existen.

        evaluador : objeto Evaluador (ej. EvaluadorLLMv1)
            Objeto encargado de evaluar evidencia (p. ej. transcripción)
            recorriendo las competencias definidas en grafo_def.
            Produce como salida un GrafoState que contiene:
            - nota por competencia
            - evidencia textual/estructurada por nodo.
            El evaluador NO define competencias: usa grafo_def.

        prioridades_aprendizaje : PrioridadesAprendizaje
            Objeto que decide el foco de aprendizaje.
            A partir de:
            - grafo_def (estructura, prerequisitos, pesos)
            - GrafoState actual (notas)
            devuelve una lista ordenada de id_nodo
            que indica en qué competencias enfocarse.

        avatar_prompt : AvatarPrompt
            Objeto que construye el prompt final de intervención.
            Usa:
            - grafo_def (descripciones, reglas de intervención)
            - GrafoState (nota actual por nodo)
            - lista de nodos priorizados
            para generar instrucciones concretas para el avatar.

        selector_prompt_base : SelectorPromptBase
            Objeto responsable de seleccionar el prompt base
            que define el contexto de la intervención.
            Ejemplos de criterios:
            - modo: diagnóstico vs entrenamiento
            - tipo de cargo
            - programa formativo
            El prompt base NO depende del evaluador.

        grafostateset : GrafoStateSet
            Memoria central del sistema.
            Almacena la evolución temporal de los estados del grafo
            (GrafoState) para cada alumno.
            Es la única fuente de verdad del historial por alumno.
        """

        self.grafo_def = grafo_def
        self.evaluador = evaluador
        self.prioridades_aprendizaje = prioridades_aprendizaje
        self.avatar_prompt = avatar_prompt
        self.selector_prompt_base = selector_prompt_base
        self.grafostateset = grafostateset

    def diagnosticar(self, alumno, evidencia):
        """
        Ejecuta el ciclo diagnóstico inicial para un alumno.

        Se utiliza cuando el alumno no tiene estados previos.
        El objetivo es levantar una línea base de desempeño.

        Parámetros
        ----------
        alumno : objeto Alumno
            Identidad del alumno (id, metadatos).
        evidencia : cualquier tipo de evidencia evaluable
            Hoy: transcripción de entrevista.
            Mañana: respuestas, logs, señales, etc.

        Retorna
        -------
        grafo_state : GrafoState
            Estado inicial del grafo con notas y evidencia.
        prompt_base : str
            Prompt base utilizado en el diagnóstico.
        """

        prompt_base = self.selector_prompt_base.obtener_prompt_base(
            alumno, modo="diagnostico"
        )

        grafo_state = self.evaluador.evaluar(
            alumno=alumno,
            evidencia=evidencia,
            grafo_def=self.grafo_def
        )

        self.grafostateset.agregar_snapshot(alumno.id, grafo_state)

        return grafo_state, prompt_base

    def entrenar(self, alumno, evidencia):
        """
        Ejecuta un ciclo adaptativo de entrenamiento.

        Se utiliza cuando el alumno ya tiene historial.
        Aplica foco de aprendizaje, prerequisitos y pesos.

        Parámetros
        ----------
        alumno : objeto Alumno
            Identidad del alumno.
        evidencia : cualquier tipo de evidencia evaluable
            Evidencia generada desde la intervención anterior.

        Retorna
        -------
        grafo_state : GrafoState
            Nuevo estado del grafo tras la evaluación.
        prompt_intervencion : str
            Prompt personalizado para la siguiente intervención.
        """

        prompt_base = self.selector_prompt_base.obtener_prompt_base(
            alumno, modo="entrenamiento"
        )

        grafo_state = self.evaluador.evaluar(
            alumno=alumno,
            evidencia=evidencia,
            grafo_def=self.grafo_def
        )

        nodos_prioritarios = self.prioridades_aprendizaje.select(
            self.grafo_def,
            grafo_state
        )

        prompt_intervencion = self.avatar_prompt.construir_prompt(
            grafo_def=self.grafo_def,
            grafo_state=grafo_state,
            nodos_prioritarios=nodos_prioritarios,
            prompt_base=prompt_base
        )

        self.grafostateset.agregar_snapshot(alumno.id, grafo_state)

        return grafo_state, prompt_intervencion

    def obtener_estado_actual(self, alumno):
        """
        Devuelve el último estado conocido del alumno.
        """
        return self.grafostateset.obtener_ultimo(alumno.id)

