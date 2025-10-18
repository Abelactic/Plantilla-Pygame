# pylint: disable=no-member

# Librerias
import pygame


# Iniciar Pygame. Con esto usamos las funciones de Pygame
# Se pone siempre al principio
pygame.init()

# Tamaño de ventana
ANCHO, ALTO = 800, 600
ventana = pygame.display.set_mode((ANCHO, ALTO))
# Titulo de la ventana
pygame.display.set_caption("Ventana básica de Pygame")


# Definir color de fondo (RGB)
# Se crea esta variable y se le dan valores de colores RGB
COLOR_FONDO = (30, 30, 60)

# Creamos una variable de ejecucion, y le damos un valor true
ejecutando = True

# Creamos un ciclo para iniciar nuestra ventana
while ejecutando:

    # Con este ciclo iniciamos los eventos de nuestro juego
    for evento in pygame.event.get():
        # Este if sirve para eliminar la ventana al presionar X
        if evento.type == pygame.QUIT:
            ejecutando = False

    # Rellenar el fondo con un color
    ventana.fill(COLOR_FONDO)

    # Actualizar la pantalla
    pygame.display.flip()

# Salir de pygame
pygame.quit()
