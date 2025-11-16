import pygame

pygame.init()

screen=pygame.display.set_mode((500,500))

red=(255,0,0)
blue=(0,255,0)
green=(0,0,255)
yellow=(255,255,0)
white=(255,255,255)
black=(0,0,0)

screen.fill(white)

position=(300,300)
radius=50
wid=2

pygame.draw.circle(screen,red,position,radius,wid)
pygame.display.update()

class MyCircle():
    def __init__(self,color,position,radius,wid=0):
        self.color=color
        self.position=position
        self.radius=radius
        self.width=wid
        self.screen=screen 

    def draw(self):
        pygame.draw.circle(self.screen,self.color,self.position,self.radius,self.width)
    
    def grow(self,r):
        self.radius = self.radius + r
        pygame.draw.circle(self.screen,self.color,self.position,self.radius,self.width)

blueCircle=MyCircle(blue,position,radius+90,4)
redCircle=MyCircle(red,position,radius+70,3)
yellowCircle=MyCircle(yellow,position,radius+25,2)
blackCircle=MyCircle(black,position,radius+45,7)
greenCircle=MyCircle(green,position,radius+80,6)

while True:
    pygame.display.update()
    for event in pygame.event.get():
        if event.type== pygame.QUIT:
            pygame.quit()
        if event.type==pygame.MOUSEBUTTONDOWN:
            #MOUSEBUTTONDOWN=mouse click
            blueCircle.draw()
            redCircle.draw()
            yellowCircle.draw()
            blackCircle.draw()
            greenCircle.draw()
        if event.type==pygame.MOUSEBUTTONUP:
            #MOUSEBUTTONUP=mouse release
            blueCircle.grow(1)
            redCircle.grow(1)
            yellowCircle.grow(1)
            blackCircle.grow(1)
            greenCircle.grow(1)
        if event.type==pygame.MOUSEMOTION:
            pos=pygame.mouse.get_pos()
            blackCircle=MyCircle(black,pos,5)
            blackCircle.draw()
        