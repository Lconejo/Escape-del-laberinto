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

#estructura de los mapas

nivel_1 = {
    "ancho" : N,
    "largo" : N,
    "inicio_p": (1,1),
    "inicio_g": (8,10),
    "salida": (10,10),
    "muros": (
        (5,10),(6,9), (3,8), (7,7), (4,6), (6,6), (7,6), (3,5), (3,5), (7), (8), )
}

nivel_2 = [
    "....#..G.E",
    ".....#....",
    "..#.......",
    "......#...",
    "...#......",
    ".....##...",
    "..##......",
    "......#...",
    "...#..#...",
    "P..#......"
]

nivel_3 = [
    
]

def generar_mapa():
    pass