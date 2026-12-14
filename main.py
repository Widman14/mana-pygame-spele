import pygame
import random

pygame.init()

# Ekrana izmers
platums = 800
augstums = 600
ekrans = pygame.display.set_mode((platums, augstums))
pygame.display.set_caption("Zvaigznu kerajs")
pulkstenis = pygame.time.Clock()

# Krasas
melna = (10, 12, 35)
zila = (70, 130, 255)
balta = (255, 255, 255)
dzeltena = (255, 220, 60)

fonts = pygame.font.SysFont("arial", 28)

# Speletajs
speletajs = pygame.Rect(370, 520, 60, 35)
speletaja_atrums = 7

# Zvaigzne
zvaigzne = pygame.Rect(random.randint(20, 750), -30, 25, 25)
zvaigznes_atrums = 4
punkti = 0

darbojas = True

while darbojas:
    pulkstenis.tick(60)

    for notikums in pygame.event.get():
        if notikums.type == pygame.QUIT:
            darbojas = False

    # Speletaja vadiba
    taustini = pygame.key.get_pressed()
    if taustini[pygame.K_LEFT] or taustini[pygame.K_a]:
        speletajs.x -= speletaja_atrums
    if taustini[pygame.K_RIGHT] or taustini[pygame.K_d]:
        speletajs.x += speletaja_atrums

    if speletajs.left < 0:
        speletajs.left = 0
    if speletajs.right > platums:
        speletajs.right = platums

    # Zvaigznes kustiba un savaksana
    zvaigzne.y += zvaigznes_atrums

    if speletajs.colliderect(zvaigzne):
        punkti += 1
        zvaigzne.x = random.randint(20, 750)
        zvaigzne.y = -30

    if zvaigzne.top > augstums:
        zvaigzne.x = random.randint(20, 750)
        zvaigzne.y = -30

    # Attelosana
    ekrans.fill(melna)
    pygame.draw.rect(ekrans, zila, speletajs)
    pygame.draw.circle(ekrans, dzeltena, zvaigzne.center, 12)

    teksts = fonts.render("Punkti: " + str(punkti), True, balta)
    ekrans.blit(teksts, (20, 15))

    pygame.display.update()

pygame.quit()
