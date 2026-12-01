import pygame

# Boss: la Ventana Congelada
# Su loop nunca escucha los eventos:
# Windows dice "No responde" y la X no la cierra.
# Para salir, cierra la terminal.
pygame.init()
pantalla = pygame.display.set_mode((800, 600))
pygame.display.set_caption("La Ventana Congelada")

while True:
    pantalla.fill((30, 30, 60))
    pygame.display.flip()
