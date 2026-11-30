"""Agente guardián del nivel 3 basado en conocimiento proposicional."""

from collections import defaultdict, namedtuple

from src.mapas import nivel_3


# Cada regla es una cláusula de Horn: (premisas, conclusión).
Regla = namedtuple("Regla", ("premisas", "conclusion"))

JUGADOR_ARRIBA = "JUGADOR_ARRIBA"
JUGADOR_ABAJO = "JUGADOR_ABAJO"
JUGADOR_IZQUIERDA = "JUGADOR_IZQUIERDA"
JUGADOR_DERECHA = "JUGADOR_DERECHA"
JUGADOR_DETECTADO = "JUGADOR_DETECTADO"
NO_DETECTADO = "NO_DETECTADO"

MOVER_ARRIBA = "MOVER_ARRIBA"
MOVER_ABAJO = "MOVER_ABAJO"
MOVER_IZQUIERDA = "MOVER_IZQUIERDA"
MOVER_DERECHA = "MOVER_DERECHA"
PATRULLAR = "PATRULLAR"

REGLAS = (
    Regla((JUGADOR_ARRIBA,), JUGADOR_DETECTADO),
    Regla((JUGADOR_ABAJO,), JUGADOR_DETECTADO),
    Regla((JUGADOR_IZQUIERDA,), JUGADOR_DETECTADO),
    Regla((JUGADOR_DERECHA,), JUGADOR_DETECTADO),
    Regla((JUGADOR_DETECTADO, JUGADOR_ARRIBA), MOVER_ARRIBA),
    Regla((JUGADOR_DETECTADO, JUGADOR_ABAJO), MOVER_ABAJO),
    Regla((JUGADOR_DETECTADO, JUGADOR_IZQUIERDA), MOVER_IZQUIERDA),
    Regla((JUGADOR_DETECTADO, JUGADOR_DERECHA), MOVER_DERECHA),
    Regla((NO_DETECTADO,), PATRULLAR),
)

ACCIONES_CAPTURA = (
    (MOVER_ARRIBA, (0, 1)),
    (MOVER_ABAJO, (0, -1)),
    (MOVER_IZQUIERDA, (-1, 0)),
    (MOVER_DERECHA, (1, 0)),
)


class BaseConocimiento:
    """Almacena hechos y deduce consecuencias usando encadenamiento hacia adelante."""

    def __init__(self, reglas=REGLAS):
        self.hechos = set()
        self.reglas = tuple(reglas)

    def decir(self, hecho):
        """TELL: incorpora un hecho a la base de conocimiento."""
        self.hechos.add(hecho)

    def preguntar(self, proposicion):
        """ASK: indica si la proposición se deduce de los hechos y las reglas."""
        agenda = list(self.hechos)
        inferido = set()
        cuenta = [len(regla.premisas) for regla in self.reglas]
        reglas_por_premisa = defaultdict(list)

        for indice, regla in enumerate(self.reglas):
            for premisa in regla.premisas:
                reglas_por_premisa[premisa].append(indice)

        while agenda:
            hecho = agenda.pop()
            if hecho == proposicion:
                return True

            if hecho in inferido:
                continue
            inferido.add(hecho)

            for indice in reglas_por_premisa[hecho]:
                cuenta[indice] -= 1
                if cuenta[indice] == 0:
                    conclusion = self.reglas[indice].conclusion
                    if conclusion not in inferido:
                        agenda.append(conclusion)

        return False


class Nivel3:
    """Guardián que patrulla y captura al jugador cuando lo detecta junto a él."""

    def __init__(self, mapa=None):
        mapa = nivel_3 if mapa is None else mapa
        self.ruta_guardian = tuple(mapa["patrullaje"])
        if len(self.ruta_guardian) < 2:
            raise ValueError("La ruta de patrullaje debe tener al menos dos posiciones.")
        if any(
            abs(actual[0] - siguiente[0]) + abs(actual[1] - siguiente[1]) != 1
            for actual, siguiente in zip(
                self.ruta_guardian,
                self.ruta_guardian[1:] + self.ruta_guardian[:1],
            )
        ):
            raise ValueError("Cada paso de la ruta de patrullaje debe ser adyacente.")

        self.indice_patrulla = 0
        self.muros = mapa["muros"]

    def percibir(self, pos_agente, pos_jugador):
        """Devuelve las proposiciones verdaderas según las cuatro celdas adyacentes."""
        x, y = pos_agente
        percepciones = set()

        if pos_jugador == (x, y + 1):
            percepciones.add(JUGADOR_ARRIBA)
        elif pos_jugador == (x, y - 1):
            percepciones.add(JUGADOR_ABAJO)
        elif pos_jugador == (x - 1, y):
            percepciones.add(JUGADOR_IZQUIERDA)
        elif pos_jugador == (x + 1, y):
            percepciones.add(JUGADOR_DERECHA)
        else:
            percepciones.add(NO_DETECTADO)

        return percepciones

    def seleccionar_accion(self, pos_agente, pos_jugador):
        """Interpreta la percepción, la añade a la BC y pregunta qué acción se deduce."""
        base = BaseConocimiento()
        for percepcion in self.percibir(pos_agente, pos_jugador):
            base.decir(percepcion)

        # Las percepciones cardinales son excluyentes; basta una conclusión verdadera.
        for accion, _ in ACCIONES_CAPTURA:
            if base.preguntar(accion):
                return accion
        if base.preguntar(PATRULLAR):
            return PATRULLAR
        return None

    def avanzar_patrulla(self, pos_agente):
        """Avanza una celda en el ciclo y devuelve la nueva posición del guardián."""
        try:
            self.indice_patrulla = self.ruta_guardian.index(pos_agente)
        except ValueError as error:
            raise ValueError(
                "El guardián debe encontrarse en una posición de su ruta de patrullaje."
            ) from error

        self.indice_patrulla = (self.indice_patrulla + 1) % len(self.ruta_guardian)
        siguiente = self.ruta_guardian[self.indice_patrulla]
        if siguiente in self.muros:
            raise ValueError("La ruta de patrullaje contiene una posición bloqueada.")
        return siguiente

    def siguiente_movimiento(self, pos_agente, pos_jugador):
        """Devuelve exactamente una nueva posición: captura o un paso de patrulla."""
        if pos_agente == pos_jugador:
            return pos_agente

        accion = self.seleccionar_accion(pos_agente, pos_jugador)
        if accion == PATRULLAR:
            return self.avanzar_patrulla(pos_agente)
        if accion is None:
            raise RuntimeError("La base de conocimiento no pudo inferir una acción.")

        desplazamientos = dict(ACCIONES_CAPTURA)
        dx, dy = desplazamientos[accion]
        siguiente = (pos_agente[0] + dx, pos_agente[1] + dy)
        if siguiente in self.muros:
            raise ValueError("La acción inferida intentaría atravesar un muro.")
        return siguiente
