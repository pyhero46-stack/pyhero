import random
import pygame

pygame.init()
pantalla = pygame.display.set_mode((800, 600))
pygame.display.set_caption("PyHero y la lluvia de monedas (misión)")
reloj = pygame.time.Clock()
fuente = pygame.font.Font(None, 50)

img_heroe = pygame.image.load("pyhero.png")
img_moneda = pygame.image.load("moneda.png")
heroe = img_heroe.get_rect(x=370, y=480)
moneda = img_moneda.get_rect(x=random.randint(0, 760), y=0)  # empieza arriba
velocidad = 5
vel_moneda = 4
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

    # La moneda cae: para bajar, a la y le sumas
    moneda.y += vel_moneda
    if moneda.bottom > 560:  # llegó al suelo sin que la atraparas: de nuevo arriba
        moneda.x = random.randint(0, 760)
        moneda.y = 0

    if heroe.colliderect(moneda):
        puntos += 1
        moneda.x = random.randint(0, 760)  # la atrapaste: otra moneda, arriba
        moneda.y = 0

    pantalla.fill((30, 30, 60))
    pygame.draw.rect(pantalla, (60, 140, 60), (0, 560, 800, 40))
    pantalla.blit(img_moneda, moneda)
    pantalla.blit(img_heroe, heroe)
    marcador = fuente.render(f"Puntos: {puntos}", True, (255, 255, 255))
    pantalla.blit(marcador, (20, 20))
    pygame.display.flip()
    reloj.tick(60)

pygame.quit()
