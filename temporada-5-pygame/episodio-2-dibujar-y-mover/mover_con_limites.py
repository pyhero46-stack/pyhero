import pygame

pygame.init()
pantalla = pygame.display.set_mode((800, 600))
pygame.display.set_caption("PyHero se mueve")
reloj = pygame.time.Clock()

heroe = pygame.Rect(375, 450, 50, 50)  # x, y, ancho, alto
velocidad = 5

corriendo = True
while corriendo:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            corriendo = False

    # Actualizar: las flechas lo mueven
    teclas = pygame.key.get_pressed()
    if teclas[pygame.K_LEFT]:
        heroe.x -= velocidad
    if teclas[pygame.K_RIGHT]:
        heroe.x += velocidad

    # Los límites: no lo dejes salir de la pantalla
    if heroe.left < 0:
        heroe.left = 0
    if heroe.right > 800:
        heroe.right = 800

    # Dibujar: el fondo, el cuerpo y los ojos
    pantalla.fill((30, 30, 60))
    pygame.draw.rect(pantalla, (255, 200, 0), heroe)
    pygame.draw.circle(pantalla, (0, 0, 0), (heroe.x + 15, heroe.y + 18), 5)
    pygame.draw.circle(pantalla, (0, 0, 0), (heroe.x + 35, heroe.y + 18), 5)
    pygame.display.flip()
    reloj.tick(60)

pygame.quit()
