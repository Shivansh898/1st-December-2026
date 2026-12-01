import pygame

pygame.init()

screen = pygame.display.set_mode((600,600))

bulb_on = pygame.image.load("1st December 2026/images/bulb_on.png")
bulb_off = pygame.image.load("1st December 2026/images/bulb_off.png")

font = pygame.font.SysFont("arial",80)

state = False

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            quit()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                state = not state

    screen.fill("black")

    if state:
        screen.blit(bulb_on,(150,100))
        text = font.render("ON",True,"green")
    else:
        screen.blit(bulb_off,(150,100))
        text = font.render("OFF",True,"red")

    screen.blit(text,(220,450))

    pygame.display.update()