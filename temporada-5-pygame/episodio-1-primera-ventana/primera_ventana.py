import pygame

pygame.init()
pantalla = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Mi primer juego")
reloj = pygame.time.Clock()

corriendo = True
while corriendo:
    # 1. Escuchar: ¿qué hizo el jugador?
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            corriendo = False

    # 2. Dibujar: pintas la pantalla y la muestras
    pantalla.fill((30, 30, 60))  # azul noche
    pygame.display.flip()
    reloj.tick(60)  # 60 cuadros por segundo

pygame.quit()
