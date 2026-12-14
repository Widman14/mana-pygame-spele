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
sarkana = (240, 75, 75)
zala = (70, 220, 140)

fonts = pygame.font.SysFont("arial", 28)

# Speletajs
speletajs = pygame.Rect(370, 520, 60, 35)
speletaja_atrums = 7

# Krītosie objekti
objekti = []
punkti = 0
dzivibas = 3
pedejais_objekts = pygame.time.get_ticks()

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

    speletajs.clamp_ip(pygame.Rect(0, 0, platums, augstums))

    # Jaunu objektu veidosana
    tagad = pygame.time.get_ticks()
    if tagad - pedejais_objekts > 800:
        veids = "zvaigzne" if random.random() < 0.75 else "meteors"
        izmers = 25 if veids == "zvaigzne" else 30
        objekti.append({
            "taisnsturis": pygame.Rect(random.randint(20, platums - 40), -30, izmers, izmers),
            "veids": veids
        })
        pedejais_objekts = tagad

    # Objektu kustiba un sadursmes
    for objekts in objekti[:]:
        taisnsturis = objekts["taisnsturis"]
        taisnsturis.y += 4

        if speletajs.colliderect(taisnsturis):
            if objekts["veids"] == "zvaigzne":
                punkti += 1
            else:
                dzivibas -= 1
            objekti.remove(objekts)
        elif taisnsturis.top > augstums:
            objekti.remove(objekts)

    # Attelosana
    ekrans.fill(melna)
    pygame.draw.polygon(ekrans, zila, [
        (speletajs.centerx, speletajs.top),
        (speletajs.left, speletajs.bottom),
        (speletajs.centerx, speletajs.bottom - 10),
        (speletajs.right, speletajs.bottom)
    ])

    for objekts in objekti:
        taisnsturis = objekts["taisnsturis"]
        if objekts["veids"] == "zvaigzne":
            pygame.draw.circle(ekrans, dzeltena, taisnsturis.center, 12)
        else:
            pygame.draw.circle(ekrans, sarkana, taisnsturis.center, 15)

    ekrans.blit(fonts.render("Punkti: " + str(punkti), True, balta), (20, 15))
    ekrans.blit(fonts.render("Dzivibas: " + str(dzivibas), True, zala), (620, 15))

    pygame.display.update()

pygame.quit()
