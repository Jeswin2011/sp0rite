import pygame
import random

pygame.init()

sprite_color_change=pygame.USEREVENT+1
bg_color_change=pygame.USEREVENT+2

blue=pygame.Color("blue")
lightblue=pygame.Color("lightblue")
darkblue=pygame.Color("darkblue")


yellow=pygame.Color("yellow")
white=pygame.Color("white")
red=pygame.Color("red")
green=pygame.Color("green")

class Sprite(pygame.sprite.Sprite):
    def __init__(self,color,width,height):
        super().__init__()
        self.image=pygame.Surface([width,height])
        self.image.fill(color)
        self.rect=self.image.get_rect()
        self.velocity=[random.choice([-1,1]),random.choice([-1,1])]
    
    def update(self):
        self.rect.move_ip(self.velocity)
        boundary_hit=False
        if self.rect.left<=0 or self.rect.right >=500:
            self.velocity[0]=-self.velocity[0]
            boundary_hit=True
        if self.rect.top<=0 or self.rect.bottom >=400:
            self.velocity[1]=-self.velocity[1]
            boundary_hit=True
        if boundary_hit:
            pygame.event.post(pygame.event.Event(sprite_color_change))
            pygame.event.post(pygame.event.Event(bg_color_change))
    def change_color(self):
        self.image.fill(random.choice([yellow,green,white,red]))
def change_bg():
    global bg_color
    bg_color=random.choice([blue,darkblue,lightblue])

All_sprites=pygame.sprite.Group()
sp1=Sprite(white,25,20)
sp1.rect.x=random.randint(0,475)
sp1.rect.y=random.randint(0,380)
All_sprites.add(sp1)
sp2=Sprite(white,25,20)
sp2.rect.x=random.randint(0,475)
sp2.rect.y=random.randint(0,380)
All_sprites.add(sp2)

screen=pygame.display.set_mode([500,400])
bg_color=blue
screen.fill(bg_color)
clock=pygame.time.Clock()
done=False
while not done:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            done=True
        elif event.type==sprite_color_change:
            sp1.change_color()
            sp2.change_color()
        elif event.type==bg_color_change:
            change_bg()
    All_sprites.update()
    screen.fill(bg_color)
    All_sprites.draw(screen)
    pygame.display.flip()
    clock.tick(240)