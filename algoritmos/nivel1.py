'''
Algoritmo A*
Nota: En clase, implementamos GBFS por lo que esta es una adaptación a A* a partir de GBFS,
solo se modificó la función f(n) = h(n), a f(n) = g(n) + h(n) y se adaptó para nuestro GridWorld 10x10

Se considera un peso unitario en los movimientos.
'''
import heapq
from src import mapas

acciones = {
    "derecha": (1, 0),
    "arriba": (0, 1),
    "izquierda": (-1, 0),
    "abajo": (0, -1)
}

def hacer_nodo(estado, padre, accion, costo_camino, profundidad):
    return {
        "estado": estado,
        "padre": padre,
        "accion": accion,
        "costo_camino": costo_camino,
        "profundidad": profundidad
    }

def expandir(nodo, problema):
    sucesores = []
    for accion, estado in problema["funcion_sucesora"](nodo["estado"]):
        nuevo_nodo = hacer_nodo(
            estado,
            nodo,
            accion,
            nodo["costo_camino"] + problema["costo_accion"](
                nodo["estado"],
                accion,
                estado
            ),
            nodo["profundidad"] + 1
        )
        sucesores.append(nuevo_nodo)
    return sucesores

def solucion(nodo):
    camino = []
    while nodo["padre"] is not None:
        camino.append((nodo["padre"]["estado"], nodo["accion"]))
        nodo = nodo["padre"]
    camino.reverse()
    return camino

class FronteraPrioridad:
    def __init__(self, f):
        self.f = f
        self.heap = []
        self.contador = 0

    def pendientes(self):
        return len(self.heap)

    def get(self):
        _, _, nodo = heapq.heappop(self.heap)
        return nodo

    def put(self, nodos):
        for nodo in nodos:
            prioridad = self.f(nodo)
            heapq.heappush(self.heap, (prioridad, self.contador, nodo))
            self.contador += 1

def busqueda_grafo(problema, frontera):
    cerrado = set()
    nodo_raiz = hacer_nodo(problema["estado_inicial"], None, None, 0, 0)
    frontera.put([nodo_raiz])

    while frontera.pendientes():
        nodo = frontera.get()

        if problema["test_objetivo"](nodo["estado"]):
            return solucion(nodo)

        if nodo["estado"] not in cerrado:
            cerrado.add(nodo["estado"])
            frontera.put(expandir(nodo, problema))

    return None

#se borró: crear_escenario()

#esta función antes se llamaba crear_problema(), recibe la posición del jugador, la del agente y el mapa del nivel 1, funcion principal
def siguiente_movimiento1(pos_agente, pos_jugador, mapa):
    ancho = mapa["ancho"]
    muros = mapa["muros"]
    largo = mapa["largo"]

    def es_valido_obs(x, y):
        return 1 <= x <= ancho and 1 <= y <= largo and (x, y) not in muros

    def sucesor_fn_obs(estado):
        x, y = estado
        sucesores = []
        for accion, (dx, dy) in acciones.items():
            nx, ny = x + dx, y + dy
            if es_valido_obs(nx, ny):
                sucesores.append((accion, (nx, ny)))
        return sucesores

    def test_objetivo_obs(estado):
        return estado == pos_jugador

    def a_estrella(nodo):
        return nodo["costo_camino"] + h(nodo, pos_jugador) #problema['estado_objetivo'] = pos_jugador

    problema = {
        "ancho": ancho,
        "largo": largo,
        "muros": muros,
        "estado_inicial": pos_agente,
        "estado_objetivo": pos_jugador,
        "funcion_sucesora": sucesor_fn_obs,
        "test_objetivo": test_objetivo_obs,
        "costo_accion": lambda s, a, sp: 1
    }
    #el agente realiza el primer movimiento
    frontera = FronteraPrioridad(a_estrella)
    camino = busqueda_grafo(problema, frontera)
    if camino:
        primera_accion = camino[0][1]
        dx,dy = acciones[primera_accion]
        x,y = pos_agente
        siguiente_movimiento = (x + dx, y + dy)
        return siguiente_movimiento
    else:
        return pos_agente


#se borró mostrar()
def h(nodo, objetivo):
    x, y = nodo["estado"]
    xg, yg = objetivo
    return abs(x - xg) + abs(y - yg)

if __name__ == "__main__":
    mov = siguiente_movimiento1(mapas.nivel_1['inicio_g'], mapas.nivel_1['inicio_p'], mapas.nivel_1)
    print(mov)
