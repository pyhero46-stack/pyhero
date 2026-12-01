import random
import pygame

pygame.init()
pantalla = pygame.display.set_mode((800, 600))
pygame.display.set_caption("PyHero: atrapa monedas, esquiva bugs")
reloj = pygame.time.Clock()
fuente = pygame.font.Font(None, 50)

# Los sprites y los sonidos
img_heroe = pygame.image.load("pyhero.png")
img_moneda = pygame.image.load("moneda.png")
img_bug = pygame.image.load("bug.png")
sonido_moneda = pygame.mixer.Sound("moneda.wav")
sonido_golpe = pygame.mixer.Sound("golpe.wav")


def mandar_arriba(cosa):
    """Manda una moneda o un bug arriba de la pantalla, en un lugar al azar."""
    cosa.x = random.randint(0, 800 - cosa.width)
    cosa.y = random.randint(-300, -cosa.height)


heroe = img_heroe.get_rect(x=370, y=480)
moneda = img_moneda.get_rect()
mandar_arriba(moneda)
bugs = []  # una lista con 3 bugs
for i in range(3):
    bug = img_bug.get_rect()
    mandar_arriba(bug)
    bugs.append(bug)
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

    # La moneda cae: si la atrapas, ¡un punto!
    moneda.y += 4
    if heroe.colliderect(moneda):
        puntos += 1
        sonido_moneda.play()
        mandar_arriba(moneda)
    if moneda.bottom > 560:
        mandar_arriba(moneda)

    # Los bugs caen: si te pegan… suena el golpe
    for bug in bugs:
        bug.y += 5
        if heroe.colliderect(bug):
            sonido_golpe.play()
            mandar_arriba(bug)
        if bug.bottom > 560:
            mandar_arriba(bug)

    # Dibujar
    pantalla.fill((30, 30, 60))
    pygame.draw.rect(pantalla, (60, 140, 60), (0, 560, 800, 40))
    pantalla.blit(img_moneda, moneda)
    for bug in bugs:
        pantalla.blit(img_bug, bug)
    pantalla.blit(img_heroe, heroe)
    marcador = fuente.render(f"Puntos: {puntos}", True, (255, 255, 255))
    pantalla.blit(marcador, (20, 20))
    pygame.display.flip()
    reloj.tick(60)

pygame.quit()
