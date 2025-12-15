import pygame


HEIGHT = 800
WIDTH = 1000
TITLE = "Recycle Marathon"

screen = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption(TITLE)

bag = pygame.image.load("bag.png")
bin = pygame.image.load("bin.png")
box = pygame.image.load("crate.png")
paper = pygame.image.load("item1.png")
pencil = pygame.image.load("pencil.png")
background = pygame.image.load("recycle.png")
run = True
while run == True :
    screen.blit(background,(0,0))
    for event in pygame.event.get() :
        if event.type == pygame.QUIT :
            run = False
    pygame.display.update()        