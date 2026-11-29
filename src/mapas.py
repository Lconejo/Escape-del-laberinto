'''
Convenciones:
    P: Jugador Humano
    G: Agente Perseguidor
    E: Salida
    #: Obstáculo
    .: Celda libre
'''

#tamaño de la cuadrícula
N = 10

#estructura de los mapas usando coordenadas (x e y van de 1 a 10)

nivel_1 = {
    "ancho" : N,
    "largo" : N,
    "inicio_p": (1,1),
    "inicio_g": (8,10),
    "salida": (10,10),
    "muros": {
        (5,10),(6,9),(3,8),(7,7),(4,6),(6,5),(7,5),(3,4),(4,4),(7,3),(4,2),(7,2),(4,1)
    }
}

nivel_2 = {
    "ancho" : N,
    "largo" : N,
    "inicio_p": (1,1),
    "inicio_g": (7,10),
    "salida": (10,10),
    "muros": {
        (2,9),(3,9),(7,9),(4,8),(7,8),(2,7),(4,7),(2,6),(6,6),(7,6),(4,5),(1,4),(2,4),(4,4),(6,4),(7,4),(8,4),(4,3),
        (2,2),(3,2),(6,2),(9,2),(6,1)
    }
}

nivel_3 = {
    "ancho" : N,
    "largo" : N,
    "inicio_p": (1,1),
    "inicio_g": (8,9),
    "salida": (10,10),
    "muros": {
        (7,10),(7,9),(5,8),(7,7),(4,6),(6,5),(2,4),(3,4),(6,4),(6,3),(3,2),(4,2)
    },
    "patrullaje": ((8,9),(9,9),(9,8),(8,8))
}

mapas = {1: nivel_1, 2: nivel_2, 3: nivel_3}

def generar_mapa(nivel_mapa : int):
    if nivel_mapa not in mapas:
        raise ValueError("Mapa invalido :(")
    return mapas[nivel_mapa]

    '''
    mapa = mapas[nivel_mapa]
    #asignaciones
    jugador = mapa["inicio_p"]
    agente = mapa["inicio_g"]
    muros = mapa["muros"]
    salida = mapa["salida"]

    print(f"\nNivel: {nivel_mapa}")

    #genera el mapa en la terminal (provisional)
    for y in range(N, 0, -1):
        fila = f"{y:2d} | "
        for x in range(1, N + 1):
            pos = (x, y)
            if pos == jugador:
                fila += "P "
            elif pos == agente:
                fila += "G "
            elif pos == salida:
                fila += "E "
            elif pos in muros:
                fila += "# "
            else:
                fila += ". "
        print(fila)

    print("   +" + "--" * N)
    print("     " + " ".join(str(x) for x in range(1, N + 1)))
    


if __name__ == "__main__":
    for n in (1, 2, 3):
        generar_mapa(n)
'''
