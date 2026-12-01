import random
import pygame

pygame.init()
pantalla = pygame.display.set_mode((800, 600))
pygame.display.set_caption("PyHero y las monedas (sin fantasmas)")
reloj = pygame.time.Clock()
fuente = pygame.font.Font(None, 50)

# Los sprites: el dibujo de PyHero y el de la moneda
img_heroe = pygame.image.load("pyhero.png")
img_moneda = pygame.image.load("moneda.png")
heroe = img_heroe.get_rect(x=370, y=480)
moneda = img_moneda.get_rect(x=random.randint(0, 760), y=520)
velocidad = 5
puntos = 0

corriendo = True
while corriendo:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            corriendo = False

    teclas = pygame.key.get_pressed()
    if teclas[pygame.K_LEFT]:
        heroe.x -= velocidad
    if teclas[pygame.K_RIGHT]:
        heroe.x += velocidad
    heroe.clamp_ip(pantalla.get_rect())

    # ¿Chocó con la moneda? ¡Un punto!
    if heroe.colliderect(moneda):
        puntos += 1
        moneda.x = random.randint(0, 760)  # ¡a otro lugar al azar!

    # Dibujar: el fondo, el suelo, la moneda, PyHero y el marcador
    pantalla.fill((30, 30, 60))
    pygame.draw.rect(pantalla, (60, 140, 60), (0, 560, 800, 40))
    pantalla.blit(img_moneda, moneda)
    pantalla.blit(img_heroe, heroe)
    marcador = fuente.render(f"Puntos: {puntos}", True, (255, 255, 255))
    pantalla.blit(marcador, (20, 20))
    pygame.display.flip()
    reloj.tick(60)

pygame.quit()
