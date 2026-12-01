import pygame

pygame.init()

screen = pygame.display.set_mode((600,600))

rocket = pygame.image.load("1st December 2026/images/rocket.png")

x = 250
y = 250
speed = 5

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            quit()

    keys = pygame.key.get_pressed()

    if keys[pygame.K_LSHIFT]:
        speed = 10
    else:
        speed = 5

    if keys[pygame.K_UP]:
        y -= speed
    if keys[pygame.K_DOWN]:
        y += speed
    if keys[pygame.K_LEFT]:
        x -= speed
    if keys[pygame.K_RIGHT]:
        x += speed

    screen.fill("black")
    screen.blit(rocket,(x,y))

    pygame.display.update()




    