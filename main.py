import pygame
import random

pygame.init()

# EKRANA IESTATIJUMI
platums = 800
augstums = 600
ekrans = pygame.display.set_mode((platums, augstums))
pygame.display.set_caption("Zvaigznu kerajs")
pulkstenis = pygame.time.Clock()

# KRASAS
melna = (10, 12, 35)
balta = (255, 255, 255)
zila = (70, 130, 255)
dzeltena = (255, 220, 60)
sarkana = (240, 75, 75)
zala = (70, 220, 140)

# TEKSTS
fonts = pygame.font.SysFont("arial", 28)
liels_fonts = pygame.font.SysFont("arial", 55)

# SPELETAJS
speletajs = pygame.Rect(370, 520, 60, 35)
atrums = 7

# SPELES MAINIGIE
objekti = []
punkti = 0
dzivibas = 3
spelet = False
sakuma_ekrans = True
pedejais_objekts = pygame.time.get_ticks()

# FONA ZVAIGZNES
fona_zvaigznes = []
for i in range(100):
    fona_zvaigznes.append((
        random.randint(0, platums),
        random.randint(0, augstums)
    ))


def zimet_tekstu(teksts, fonts, krasa, x, y):
    attels = fonts.render(str(teksts), True, krasa)
    ekrans.blit(attels, (x, y))


def sakt_speli():
    global punkti, dzivibas, objekti, spelet
    global sakuma_ekrans, pedejais_objekts

    punkti = 0
    dzivibas = 3
    objekti = []
    speletajs.x = 370
    spelet = True
    sakuma_ekrans = False
    pedejais_objekts = pygame.time.get_ticks()


def zimet_fonu():
    ekrans.fill(melna)
    for zvaigzne in fona_zvaigznes:
        pygame.draw.circle(ekrans, (100, 110, 150), zvaigzne, 2)


def zimet_speletaju():
    pygame.draw.polygon(ekrans, zila, [
        (speletajs.centerx, speletajs.top),
        (speletajs.left, speletajs.bottom),
        (speletajs.centerx, speletajs.bottom - 10),
        (speletajs.right, speletajs.bottom)
    ])
    pygame.draw.circle(ekrans, balta, speletajs.center, 5)


def izveidot_objektu():
    x = random.randint(20, platums - 40)
    veids = "zvaigzne" if random.random() < 0.75 else "meteors"
    objekti.append({
        "x": x,
        "y": -30,
        "atrums": random.randint(3, 5),
        "veids": veids
    })


def parvietot_objektus():
    global punkti, dzivibas, spelet

    for objekts in objekti[:]:
        objekts["y"] += objekts["atrums"] + punkti // 10

        izmers = 25 if objekts["veids"] == "zvaigzne" else 30
        taisnsturis = pygame.Rect(objekts["x"], objekts["y"], izmers, izmers)

        if speletajs.colliderect(taisnsturis):
            if objekts["veids"] == "zvaigzne":
                punkti += 1
            else:
                dzivibas -= 1
            objekti.remove(objekts)
        elif objekts["y"] > augstums:
            objekti.remove(objekts)

    if dzivibas <= 0:
        spelet = False


def zimet_objektus():
    for objekts in objekti:
        if objekts["veids"] == "zvaigzne":
            pygame.draw.circle(
                ekrans, dzeltena,
                (objekts["x"] + 12, objekts["y"] + 12), 12
            )
        else:
            pygame.draw.circle(
                ekrans, sarkana,
                (objekts["x"] + 15, objekts["y"] + 15), 15
            )


def zimet_rezultatu():
    zimet_tekstu("Punkti: " + str(punkti), fonts, balta, 20, 15)
    zimet_tekstu("Dzivibas: " + str(dzivibas), fonts, zala, 620, 15)


# GALVENAIS SPELES CIKLS
darbojas = True

while darbojas:
    pulkstenis.tick(60)

    for notikums in pygame.event.get():
        if notikums.type == pygame.QUIT:
            darbojas = False
        if notikums.type == pygame.KEYDOWN:
            if notikums.key == pygame.K_SPACE:
                if sakuma_ekrans or not spelet:
                    sakt_speli()

    zimet_fonu()

    if sakuma_ekrans:
        zimet_tekstu("ZVAIGZNU KERAJS", liels_fonts, dzeltena, 175, 170)
        zimet_tekstu(
            "Savac zvaigznes un izvairies no meteoriem!",
            fonts, balta, 95, 270
        )
        zimet_tekstu("Spied SPACE, lai saktu!", fonts, zala, 230, 420)

    elif spelet:
        taustini = pygame.key.get_pressed()

        if taustini[pygame.K_LEFT] or taustini[pygame.K_a]:
            speletajs.x -= atrums
        if taustini[pygame.K_RIGHT] or taustini[pygame.K_d]:
            speletajs.x += atrums

        speletajs.clamp_ip(pygame.Rect(0, 0, platums, augstums))

        tagad = pygame.time.get_ticks()
        intervals = max(250, 800 - punkti * 15)

        if tagad - pedejais_objekts > intervals:
            izveidot_objektu()
            pedejais_objekts = tagad

        parvietot_objektus()
        zimet_objektus()
        zimet_speletaju()
        zimet_rezultatu()

    else:
        zimet_tekstu("SPELE BEIGUSIES!", liels_fonts, sarkana, 180, 180)
        zimet_tekstu(
            "Tavs rezultats: " + str(punkti),
            fonts, balta, 270, 280
        )
        zimet_tekstu(
            "Spied SPACE, lai speletu velreiz!",
            fonts, zala, 145, 400
        )

    pygame.display.update()

pygame.quit()
