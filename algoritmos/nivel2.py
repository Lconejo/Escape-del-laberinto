from src import mapas

acciones = {
    "derecha": (1, 0),
    "arriba": (0, 1),
    "izquierda": (-1, 0),
    "abajo": (0, -1)
}

def movimientos_validos(estado, mapa):
    x, y = estado
    ancho = mapa["ancho"]
    largo = mapa["largo"]
    muros = mapa["muros"]

    validos = []
    for accion, (dx, dy) in acciones.items():
        nx, ny = x + dx, y + dy
        if 1 <= nx <= ancho and 1 <= ny <= largo and (nx, ny) not in muros:
            validos.append((accion, (nx, ny)))

    return validos

def test_terminal(estado, mapa):
    return (estado["pos_g"] == estado["pos_p"] or
            estado["pos_p"] == mapa["salida"])

def utilidad(estado, mapa):
    if estado["pos_g"] == estado["pos_p"]:
        return 1
    elif estado["pos_p"] == estado["salida"]:
        return -1
    else:
        return 0

def h(pos_actual, objetivo):
    x, y = pos_actual
    xg, yg = objetivo
    return abs(x - xg) + abs(y - yg)

def eval_estado(estado, mapa):
    if test_terminal(estado, mapa):
        return 100 * utilidad(estado, mapa)  
    return -h(estado["pos_g"], estado["pos_p"])

def sucesores(estado, mapa):
    if test_terminal(estado, mapa):
        return []

    jugador = estado["jugador"]
    pos_actual = estado["pos_g"] if jugador == 'G' else estado["pos_p"]

    lista = []
    for accion, nueva_pos in movimientos_validos(pos_actual, mapa):
        nuevo_estado = {
            "pos_g": nueva_pos if jugador == 'G' else estado["pos_g"],
            "pos_p": nueva_pos if jugador == 'P' else estado["pos_p"],
            "jugador": 'P' if jugador == 'G' else 'G'
        }
        lista.append((accion, nuevo_estado))

    return lista

def max_valor_ab(estado, mapa, profundidad, alfa, beta):
    if test_terminal(estado, mapa):
        return eval_estado(estado, mapa)

    if profundidad == 0:
        return eval_estado(estado, mapa)

    v = -float('inf')
    for accion, s in sucesores(estado, mapa):
        v = max(v, min_valor_ab(s,  mapa, profundidad - 1, alfa, beta))
        if v >= beta:
            return v
        alfa = max(alfa, v)

    return v

def min_valor_ab(estado, mapa, profundidad, alfa, beta):
    if test_terminal(estado, mapa):
        return eval_estado(estado, mapa)

    if profundidad == 0:
            return eval_estado(estado, mapa)
    
    v = float('inf')
    for accion, s in sucesores(estado, mapa):
        v = min(v, max_valor_ab(s,  mapa, profundidad - 1, alfa, beta))
        if v <= alfa:
            return v
        beta = min(beta, v)

    return v

def decision_alfa_beta(estado, mapa, profundidad=4):
    mejor_valor = -float('inf')
    mejor_accion = None
    alfa = -float('inf')
    beta = float('inf')

    for accion, s in sucesores(estado, mapa):
        v = min_valor_ab(s, mapa, profundidad -1, alfa, beta)
        if v > mejor_valor:
            mejor_valor = v
            mejor_accion = accion
        alfa = max(alfa, mejor_valor)

    return mejor_accion

