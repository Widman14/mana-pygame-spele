import pygame

pygame.init()

# Ekrana izmers
platums = 800
augstums = 600
ekrans = pygame.display.set_mode((platums, augstums))
pygame.display.set_caption("Zvaigznu kerajs")

# Krasas
melna = (10, 12, 35)
zila = (70, 130, 255)

# Speletajs
speletajs = pygame.Rect(370, 520, 60, 35)

# Galvenais cikls
darbojas = True

while darbojas:
    for notikums in pygame.event.get():
        if notikums.type == pygame.QUIT:
            darbojas = False

    ekrans.fill(melna)
    pygame.draw.rect(ekrans, zila, speletajs)
    pygame.display.update()

pygame.quit()
