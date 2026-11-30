'''
Inteligencia Artificial - Grupo 1

        Proyecto Final 
--- Escape del laberinto ---

Integrantes:
Álvarez González Haziel
Cano Román Giselle
Chávez Hernández Miguel Angel
Ramírez Rodríguez Oscar Gael
Sánchez Bautista Luis Yael

Semestre 2027-1

'''

import pygame
import sys

# ------------------------------------------------------------------------------------------------------- Variables

# Setup del juego -------------------------------------------------
pygame.init()
screen = pygame.display.set_mode((640,640)) # tamaño de la ventana
pygame.display.set_caption("Escape del Laberinto")  #nombre de la ventana
clock = pygame.time.Clock() #reloj
dt = 0.1    #tiempo delta, tiempo desde el ultimo cuadro(frame)

# Menu/ Colores ----------------------------------------------------------------
title_font = pygame.font.SysFont("determinationregular", 40)
font = pygame.font.SysFont("determinationregular", 20)


# Laberinto / Tablero / Cuadricula -----------------------------------------------
N = 10  # tamaño

wall_color = (30,30,210) # color azul neon
cage_size = 400     # tamaño del tablero
cage_pos_x = (screen.get_width() - cage_size)/2     # posiciona en el centro de la pantalla
cage_pos_y = (screen.get_height() - cage_size)/2  +50  # poco mas abajo del centro
cell_size = cage_size/N    


# Utilidades juego --------------------------------------------------------------
turno = 'P'     # P- Jugador  G- Enemigo
num_nivel = 1   # Numero de nivel - inicializa en 1
player_win = False     # Revisa si el jugador ha ganado

# Niveles
nivel_1 = {
    "ancho" : N,
    "largo" : N,
    "inicio_p": (1,1),
    "inicio_g": (8,10),
    "salida": (10,10),
    "muros": {
        (5,10),(6,9),(3,8),(7,7),(4,6),(6,5),(7,5),(3,4),(4,4),(7,3),(4,2),(7,2),(4,1)
    },
    "pos_px": 1,    # Las posiciones que se estaran actualizando a lo largo del juego
    "pos_py": 1,
    "pos_gx": 8,
    "pos_gy": 10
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
    },
    "pos_px": 1,    # Las posiciones que se estaran actualizando a lo largo del juego
    "pos_py": 1,
    "pos_gx": 7,
    "pos_gy": 10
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
    "patrullaje": ((8,9),(9,9),(9,8),(8,8)),
    "pos_px": 1,    # Las posiciones que se estaran actualizando a lo largo del juego
    "pos_py": 1,
    "pos_gx": 8,
    "pos_gy": 9
}

mapas = {1: nivel_1, 2: nivel_2, 3: nivel_3}

# Posicion del jugador en pantalla
player_pos = pygame.Vector2( cage_pos_x , (cage_pos_y + cell_size*(N-1)) )
player_img = pygame.image.load('player.png').convert_alpha()

# Posicion del enemigo en pantalla
enemy_pos = pygame.Vector2( (cage_pos_x + cell_size*7) , cage_pos_y ) # posicion inicial nivel 1 (8,10)
enemy_img = pygame.image.load('enemy.png').convert_alpha()

# Salida
salida_pos = pygame.Vector2( (cage_pos_x + cell_size*9) , cage_pos_y ) # posicion (10,10)
salida_img = pygame.image.load('exit.png').convert()

# ------------------------------------------------------------------------------------------------------- Codigo
# Funcion principal del juego / "Game Loop" -------------------------------------------------------------
def game():
    player_win = False
    global num_nivel
    global turno
 
    while True:
        
        keypressed = None   #tecla presionada por el usuario

        # Espera a un evento del juego
        game_event = pygame.event.wait()

        if game_event.type == pygame.QUIT:  # pygame.QUIT es cuando se presiona X para cerrar ventana
            pygame.quit()
            sys.exit()

        #limpia pantalla con un color
        screen.fill("black")

        # nivel a ser utilizado
        juego = mapas[num_nivel]

        # Chequeos de condicion de victoria / perdida --------------------------------------------------------
        # Si llego a la salida
        if ((juego["pos_px"], juego["pos_py"]) == juego["salida"]):
            if num_nivel == 1:
                # cambia a nivel 2
                num_nivel = 2
            elif num_nivel == 2:
                # cambia a nivel 3
                num_nivel = 3
            elif num_nivel == 3:
                player_win = True
                menu_game_over(player_win)

            # actualiza posiciones
            juego = mapas[num_nivel]
            player_pos.x, player_pos.y = gridToScreen(juego["inicio_p"])
            enemy_pos.x, enemy_pos.y = gridToScreen(juego["inicio_g"])

        # Si esta tocando al enemigo
        if (juego["pos_px"],juego["pos_py"]) == (juego["pos_gx"], juego["pos_gy"]):
            menu_game_over(player_win)

        # Muestra en pantalla
        draw_level(num_nivel)

        # Posicion / Movimiento del jugador -------------------------------------------------------------------
        if game_event.type == pygame.KEYDOWN:
            keypressed = game_event.key

        if turno == 'P':
            if keypressed == pygame.K_w and es_valido(juego["pos_px"], juego["pos_py"]+1, num_nivel):     # W - arriba
                # es valido mover una posicion hacia arriba? 
                player_pos.y -= cell_size # mueve arriba en pantalla
                # actualiza posicion del jugador
                juego["pos_py"] += 1
                # cambia turno
                # --

            if keypressed == pygame.K_s and es_valido(juego["pos_px"], juego["pos_py"]-1, num_nivel):     # S - abajo
                # es valido mover una posicion hacia abajo?
                player_pos.y += cell_size  # mueve abajo en pantalla
                # actualiza posicion del jugador
                juego["pos_py"] -= 1
                # cambia turno
                # --

            if keypressed == pygame.K_a and es_valido(juego["pos_px"]-1, juego["pos_py"], num_nivel):     # A - izquierda
                # es valido mover una posicion hacia la izq?
                player_pos.x -= cell_size
                # actualiza posicion del jugador
                juego["pos_px"] -= 1
                # cambia turno
                # --

            if keypressed == pygame.K_d and es_valido(juego["pos_px"]+1, juego["pos_py"], num_nivel):     # D - derecha
                # es valido mover una posicion hacia la der?
                player_pos.x += cell_size
                # actualiza posicion del jugador
                juego["pos_px"] += 1
                # cambia turno
                # --
        
        #movimiento = pos_agente          # posicion actual por defecto

        if turno == 'G':
            pass
            '''
            if nivel1:
                movimiento = enemigo1.siguienteMovimiento(juego)        

            if nivel2:
                movimiento = enemigo2.siguienteMovimiento(juego)
            
            if nivel3:
                movimiento = enemigo3.siguienteMovimiento(juego)
        
                
            moverAgente(movimiento)

            # actualizar posicion del enemigo
            juego["pos_gx"], juego["pos_gy"] = movimiento

            cambia turno
            
            '''

        # para mostrar en la pantalla
        pygame.display.update()

        # limita FPS a 60
        dt = clock.tick(60) / 1000  #nota: clock.tick devuelve el tiempo en milisegundos
        dt = max(0.001, min(0.1,dt)) #para 'edge cases', si llega a haber lag


# Interfaz ---------------------------------------------------------------------------------------------
def draw_level(num_nivel):
    pygame.draw.rect(
        screen,     
        wall_color,                  
        [cage_pos_x, cage_pos_y, cage_size, cage_size],  # posicion x, posicion y, tamaño x, tamaño y
        3
    )

    #lineas grid vertical
    for n in range(1,N):
        pygame.draw.line(screen, wall_color, 
                         (cage_pos_x + cell_size*n, cage_pos_y), (cage_pos_x + cell_size*n, cage_pos_y + cage_size) 
        )
    #lineas grid horizontal
    for n in range(1,N):
        pygame.draw.line(screen, wall_color, 
                         (cage_pos_x, cage_pos_y + cell_size*n), (cage_pos_x + cage_size, cage_pos_y + cell_size*n) 
        )

    # Numero / Titulo del nivel
    text_num_nivel = str(num_nivel)
    title_pos_y = screen.get_height()//10

    text_lvl = title_font.render('Nivel '+text_num_nivel, False, "white")

    screen.blit(text_lvl, ( ((screen.get_width()-160)/2) , title_pos_y ) )

    # Dibuja al jugador en pantalla
    screen.blit(player_img, player_pos)

    # Dibuja al enemigo en pantalla
    screen.blit(enemy_img, enemy_pos)

    # Dibuja la salida
    screen.blit(salida_img, salida_pos)

    # Para los muros ------------------
    mapa = mapas[num_nivel]
    muros = mapa["muros"]

    # Coordenadas de muros en pantalla
    muros_screen = set()

    for muro in muros:
        # Transforma las coordenadas del grid a coordenadas de pantalla
        muros_screen.add(gridToScreen(muro))

    # muestra en pantalla por cada muro
    for m in muros_screen:
        pygame.draw.rect(
            screen,
            wall_color,
            [m[0], m[1], cell_size, cell_size],
            0
        )

    return

# Menus -------------------------------------------------------------------------------------------------
def menu_inicio():
    title = title_font.render('Escape del laberinto', False, "white")
    press_enter_text = font.render('Presiona E para empezar', False, "white")

    title_pos_y = screen.get_height()//12   # posicion
    
    while True:
        keypressed = None

        draw_level(1) 

        #para cubrir el titulo del nivel 1
        pygame.draw.rect(screen, "black", [0,0, screen.get_width(), cage_pos_y-5])

        # muestra el texto en la pantalla
        screen.blit(title, ( ((screen.get_width()-440)/2) , title_pos_y ) )
        screen.blit(press_enter_text, ( ((screen.get_width()/7)*2) ,title_pos_y + 70))

        for event in pygame.event.get():    #busca eventos
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                keypressed = event.key

        if keypressed == pygame.K_e:
            game()
          

        # para mostrar en la pantalla
        pygame.display.update()

def menu_game_over(player_win):
    title = title_font.render('Fin del juego', False, "white")
    press_enter_text = font.render('Presiona X para salir', False, "white")
    
    title_pos_y = screen.get_height()//6   # posicion

    # Texto del ganador
    winner_text = font.render('Perdido :(', False, "white")

    if player_win:
        winner_text = font.render('Victoria!', False, "white")

    while True:

        # muestra el texto en la pantalla
        screen.blit(title, ( ((screen.get_width()-280)/2) , title_pos_y ) )
        screen.blit(press_enter_text, ( ((screen.get_width()-240)/2) ,title_pos_y + 60))
        screen.blit(winner_text, ( ((screen.get_width()-120)/2) ,title_pos_y + 150))

        for event in pygame.event.get():    #busca eventos
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
        
        pygame.display.update()

# Utilidades juego ----------------------------------------------------------------------------------------
def gridToScreen(grid_Coords):
    # (1,1) = ( cage_pos_x + 0 ,  cage_pos_y + cell_size*(N-1) )
    # (1,10) = ( cage_pos_x + 0 ,  cage_pos_y + 0)
    # (10,10) = ( cage_pos_x + cell_size*(N-1), cage_pos_y +0 )
    # (10,1) = ( cage_pos_x + cell_size*(N-1) , cage_pos_y + cell_size*(N-1))

    screen_Coords_x = cage_pos_x + (cell_size*(grid_Coords[0]-1))

    screen_Coords_y = cage_pos_y + (cell_size*(N-grid_Coords[1]))

    sCoords = (screen_Coords_x, screen_Coords_y)

    return sCoords

def es_valido(x, y, num_nivel):
    # si se encuentra dentro del grid
    bounded = (1 <= x <= N and 1 <= y <= N )

    # para los muros
    noCollision = True
    mapa = mapas[num_nivel]
    muros = mapa["muros"]

    # por cada muro :  si muro == coords -> X no es valido
    for m in muros:
        if m == (x,y):
            noCollision = False
            break

    return bounded and noCollision

def moverAgente():
    return


menu_inicio()
