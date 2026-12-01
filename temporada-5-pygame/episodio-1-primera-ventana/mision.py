import pygame

# Misión resuelta: tu ventana, con tu título y tu color favorito, que también se cierra con Escape
pygame.init()
pantalla = pygame.display.set_mode((800, 600))
pygame.display.set_caption("La ventana de PyHero")
reloj = pygame.time.Clock()

corriendo = True
while corriendo:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            corriendo = False
        if evento.type == pygame.KEYDOWN and evento.key == pygame.K_ESCAPE:
            corriendo = False

    pantalla.fill((255, 140, 0))  # naranja
    pygame.display.flip()
    reloj.tick(60)

pygame.quit()
