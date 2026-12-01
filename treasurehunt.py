import pygame

pygame.init()

screen = pygame.display.set_mode((800,600))

bg = pygame.image.load("1st December 2026/images/bg.png")
player = pygame.image.load("1st December 2026/images/player.png")
treasure = pygame.image.load("1st December 2026/images/treasure.png")

font = pygame.font.SysFont("arial",80)

x = 50
y = 300

win = False

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                y -= 10
            if event.key == pygame.K_DOWN:
                y += 10
            if event.key == pygame.K_LEFT:
                x -= 10
            if event.key == pygame.K_RIGHT:
                x += 10

    if x >= 650 and y <= 200:
        win = True

    screen.blit(bg,(0,0))
    screen.blit(player,(x,y))
    screen.blit(treasure,(650,100))

    if win:
        text = font.render("YOU WIN!",True,"green")
        screen.blit(text,(180,250))

    pygame.display.update()