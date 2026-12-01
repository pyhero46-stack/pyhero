import pygame

pygame.init()
pantalla = pygame.display.set_mode((800, 600))
pygame.display.set_caption("PyHero se mueve (misión)")
reloj = pygame.time.Clock()

heroe = pygame.Rect(375, 450, 50, 50)  # x, y, ancho, alto
velocidad = 5

corriendo = True
while corriendo:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            corriendo = False

    # Actualizar: las cuatro flechas lo mueven
    teclas = pygame.key.get_pressed()
    if teclas[pygame.K_LEFT]:
        heroe.x -= velocidad
    if teclas[pygame.K_RIGHT]:
        heroe.x += velocidad
    if teclas[pygame.K_UP]:
        heroe.y -= velocidad  # la y crece hacia abajo: para subir, restas
    if teclas[pygame.K_DOWN]:
        heroe.y += velocidad

    # Los límites: clamp_ip lo mete dentro de la pantalla por los cuatro lados
    heroe.clamp_ip(pantalla.get_rect())

    # Dibujar: el fondo, el sol, el cuerpo y los ojos
    pantalla.fill((30, 30, 60))
    pygame.draw.circle(pantalla, (255, 140, 0), (720, 80), 50)  # el sol, arriba a la derecha
    pygame.draw.rect(pantalla, (255, 200, 0), heroe)
    pygame.draw.circle(pantalla, (0, 0, 0), (heroe.x + 15, heroe.y + 18), 5)
    pygame.draw.circle(pantalla, (0, 0, 0), (heroe.x + 35, heroe.y + 18), 5)
    pygame.display.flip()
    reloj.tick(60)

pygame.quit()
