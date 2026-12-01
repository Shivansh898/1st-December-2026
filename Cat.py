import pygame

pygame.init()

screen = pygame.display.set_mode((600,600))

cat = pygame.image.load("1st December 2026/images/cat.png")
cat = pygame.transform.scale(cat,(100,100))
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            quit()

    pos = pygame.mouse.get_pos()

    screen.fill("skyblue")
    screen.blit(cat,(pos[0],pos[1]))

    pygame.display.update()