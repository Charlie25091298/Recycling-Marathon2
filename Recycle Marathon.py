import pygame
pygame.init()
import random

HEIGHT = 600
WIDTH = 1000
TITLE = "Recycle Marathon"
start = pygame.time.get_ticks()
screen = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption(TITLE)

bag = pygame.image.load("bag.png")
bin = pygame.image.load("bin.png")
box = pygame.image.load("crate.png")
paper = pygame.image.load("item1.png")
pencil = pygame.image.load("pencil.png")
background = pygame.image.load("recycle.png")
font = pygame.font.SysFont("ariel",40)


class Recycleable(pygame.sprite.Sprite) :
    def __init__(self,i,x,y):
        super().__init__()
        self.image = i
        self.image = pygame.transform.scale(self.image,(50,50))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
class Non_recycleable(pygame.sprite.Sprite) :
    def __init__(self,i,x,y):
        super().__init__()
        self.image = i
        self.image = pygame.transform.scale(self.image,(50,50))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
class Player(pygame.sprite.Sprite) :
    def __init__(self,i,x,y):
        super().__init__()
        self.image = i
        self.image = pygame.transform.scale(self.image,(50,70))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

r_spritegroup = pygame.sprite.Group()
n_spritegroup = pygame.sprite.Group()
p_spritegroup = pygame.sprite.Group()

images = [pencil,paper,box]

player = Player(bin,10,10)
for i in range(30) :
    r_image = random.choice(images)
    r_x = random.randint(1,900)
    r_y = random.randint(1,500)
    recycleable = Recycleable(r_image,r_x,r_y)
    r_spritegroup.add(recycleable)
for i in range(30) :
    n_x = random.randint(1,900)
    n_y = random.randint(1,500)
    non_recycleable = Non_recycleable(bag,n_x,n_y)
    n_spritegroup.add(non_recycleable)
p_spritegroup.add(player)
score = 0
gamewon = False
run = True
while run == True :
    totaltime = pygame.time.get_ticks() - start
    screen.blit(background,(0,0))
    scoretext = font.render(f"Score:{score}",True,"black")
    timetext = font.render(f"Time:{totaltime / 1000}",True,"black")
    screen.blit(scoretext,(50,50))
    screen.blit(timetext,(800,50))
    r_spritegroup.draw(screen)
    n_spritegroup.draw(screen)
    p_spritegroup.draw(screen)
    if score >= 20 :
        gamewon = True
    if gamewon == True :
        gamewontext = font.render("You Won!",True,"black")
        screen.blit(gamewontext,(300,300))
        pygame.display.update()
        pygame.time.delay(2000)
        pygame.quit()
    if pygame.sprite.groupcollide(p_spritegroup,r_spritegroup,dokilla= False, dokillb= True) :
        score +=1
    if pygame.sprite.groupcollide(p_spritegroup,n_spritegroup,dokilla= False,dokillb= True) :
        score -=1

        
    for event in pygame.event.get() :
        if event.type == pygame.QUIT :
            run = False

    keyspressed = pygame.key.get_pressed()

    if keyspressed[pygame.K_w] :
        player.rect.y -=1
    if keyspressed[pygame.K_a] :
        player.rect.x -=1
    if keyspressed[pygame.K_s] :
        player.rect.y +=1
    if keyspressed[pygame.K_d] :
        player.rect.x +=1            
    pygame.display.update()        