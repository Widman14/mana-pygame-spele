import pygame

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

# Speletajs
speletajs = pygame.Rect(370, 520, 60, 35)
atrums = 7

darbojas = True

while darbojas:
    pulkstenis.tick(60)

    for notikums in pygame.event.get():
        if notikums.type == pygame.QUIT:
            darbojas = False

    # Vadiba ar bultinam vai A un D
    taustini = pygame.key.get_pressed()

    if taustini[pygame.K_LEFT] or taustini[pygame.K_a]:
        speletajs.x -= atrums
    if taustini[pygame.K_RIGHT] or taustini[pygame.K_d]:
        speletajs.x += atrums

    # Speletajs paliek ekrana
    if speletajs.left < 0:
        speletajs.left = 0
    if speletajs.right > platums:
        speletajs.right = platums

    ekrans.fill(melna)
    pygame.draw.rect(ekrans, zila, speletajs)
    pygame.display.update()

pygame.quit()
