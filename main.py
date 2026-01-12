from nodedef import NodeDef
from grafodef import GrafoDef

# =========================
# Crear grafo
# =========================

grafo = GrafoDef(id_grafo="debug_empleabilidad_v1")

# =========================
# Nodo 1: Regulación emocional
# =========================

regulacion_emocional = NodeDef(
    id_nodo="regulacion_emocional",
    nombre="Regulación emocional",
    descripcion="Capacidad de reconocer, regular y expresar emociones durante la entrevista.",
    proc_evaluacion={
        "prompt": """
Evalúa la regulación emocional del joven durante toda la entrevista.
Observa cómo maneja el nerviosismo, la frustración o la inseguridad.
Considera tanto el contenido verbal como el tono, pausas y coherencia emocional.
""",
        "escala": [1, 2, 3],
        "descripcion_por_nota": {
            1: """
El joven muestra dificultades claras para regular sus emociones.
Se observa nerviosismo persistente, bloqueos frecuentes o respuestas evasivas.
Las emociones interfieren con la capacidad de responder de forma coherente.
""",
            2: """
El joven logra regular parcialmente sus emociones.
Puede mostrar nerviosismo inicial, pero logra continuar la entrevista.
Las emociones aparecen, pero no bloquean completamente la interacción.
""",
            3: """
El joven demuestra buena regulación emocional durante la entrevista.
Mantiene calma, coherencia y estabilidad emocional.
Las emociones no interfieren en su desempeño comunicativo.
"""
        }
    },
    proc_intervencion={
        "prompt_por_nota": {
            1: """
Reduce la exigencia de la entrevista y baja el ritmo.
Valida emocionalmente al joven y normaliza el nerviosismo.
Utiliza preguntas breves y ofrece tiempo para responder.
""",
            2: """
Mantén un tono de apoyo y refuerzo positivo.
Ayuda a estructurar respuestas sin sobreproteger.
Introduce progresivamente preguntas que aumenten la seguridad.
""",
            3: """
Mantén el ritmo de la entrevista.
Introduce situaciones ligeramente desafiantes.
Refuerza la confianza y autonomía del joven.
"""
        }
    }
)

# =========================
# Nodo 2: Presentación personal
# =========================

presentacion_personal = NodeDef(
    id_nodo="presentacion_personal",
    nombre="Presentación personal",
    descripcion="Capacidad de presentarse, hablar de sí mismo y su trayectoria.",
    proc_evaluacion={
        "prompt": """
Evalúa cómo el joven se presenta a sí mismo.
Observa claridad, orden y pertinencia de la información entregada.
Considera si logra comunicar quién es y qué lo caracteriza.
""",
        "escala": [1, 2, 3],
        "descripcion_por_nota": {
            1: """
La presentación es desordenada o muy escasa.
El joven tiene dificultad para hablar de sí mismo.
La información entregada es poco clara o incompleta.
""",
            2: """
La presentación es comprensible, pero poco estructurada.
El joven logra describirse, aunque con vacilaciones.
Faltan ejemplos o mayor claridad en su relato.
""",
            3: """
La presentación es clara y bien estructurada.
El joven comunica adecuadamente quién es y su experiencia.
Utiliza ejemplos y mantiene coherencia en su discurso.
"""
        }
    },
    proc_intervencion={
        "prompt_por_nota": {
            1: """
Guía la presentación con preguntas concretas.
Ayuda a ordenar ideas paso a paso.
Modela ejemplos simples de presentación personal.
""",
            2: """
Invita a profundizar en aspectos relevantes.
Pide ejemplos específicos para reforzar el relato.
Ayuda a mejorar la estructura del discurso.
""",
            3: """
Permite una presentación más autónoma.
Haz preguntas que profundicen en su experiencia.
Refuerza la claridad y confianza mostradas.
"""
        }
    }
)

# =========================
# Nodo 3: Expectativas sobre la empresa
# =========================

expectativas_empresa = NodeDef(
    id_nodo="expectativas_empresa",
    nombre="Expectativas sobre la empresa",
    descripcion="Capacidad de expresar motivaciones y expectativas respecto al trabajo.",
    proc_evaluacion={
        "prompt": """
Evalúa cómo el joven expresa sus expectativas laborales.
Observa si comprende el rol de la empresa y el puesto.
Considera coherencia entre expectativas y contexto laboral.
""",
        "escala": [1, 2, 3],
        "descripcion_por_nota": {
            1: """
El joven tiene dificultades para expresar expectativas.
Sus respuestas son vagas o poco realistas.
No logra vincular sus intereses con la empresa.
""",
            2: """
El joven expresa algunas expectativas básicas.
Existe cierta coherencia, pero falta profundidad.
Las motivaciones están poco desarrolladas.
""",
            3: """
El joven expresa expectativas claras y realistas.
Relaciona sus intereses con la empresa y el puesto.
Muestra motivación y comprensión del contexto laboral.
"""
        }
    },
    proc_intervencion={
        "prompt_por_nota": {
            1: """
Ayuda a clarificar qué espera de un trabajo.
Explica el rol de la empresa de forma sencilla.
Guía la reflexión con ejemplos concretos.
""",
            2: """
Invita a profundizar en sus motivaciones.
Conecta expectativas con tareas reales del puesto.
Refuerza la reflexión sobre crecimiento laboral.
""",
            3: """
Plantea escenarios más específicos del trabajo.
Invita a reflexionar sobre desarrollo a futuro.
Mantén una conversación más estratégica.
"""
        }
    }
)

# =========================
# Construcción del grafo
# =========================

grafo.agregar_nodo(regulacion_emocional)
grafo.agregar_nodo(presentacion_personal)
grafo.agregar_nodo(expectativas_empresa)

# Regulación emocional es requisito de ambos
grafo.agregar_prerequisito("presentacion_personal", "regulacion_emocional")
grafo.agregar_prerequisito("expectativas_empresa", "regulacion_emocional")

# =========================
# Debug básico
# =========================

print("Nodos:", grafo.todos_los_nodos())
print("Prerequisitos presentación:", grafo.get_prerequisitos("presentacion_personal"))
print("Prerequisitos expectativas:", grafo.get_prerequisitos("expectativas_empresa"))
