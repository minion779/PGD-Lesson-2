import pygame

pygame.init()

screen = pygame.display.set_mode((800,800))

black = (0,0,0) 
white = (255,255,255)
red = (255,0,0)
green = (0,255,0)
blue = (0,0,255)

screen.fill(red)

class Circ():
    #init function gets caled when an object is created.
    def __init__(self, color, dimension, radius):
        self.color = color
        self.screen = screen
        self.dimension = dimension
        self.radius = radius

    def circ_draw(self):
        self.circ_draw = pygame.draw.circle(self.screen, self.color, self.dimension, self.radius)

#objects

greenCirc = Circ(green, (50,20), 20)
#object_name.function()
greenCirc.circ_draw()         

blueCirc = Circ(blue, (300, 350), 102)
blueCirc.circ_draw()

blackCirc = Circ(black, (500, 720), 85)
blackCirc.circ_draw()

whiteCirc = Circ(white, (385, 487), 40)
whiteCirc.circ_draw()

purpleCirc = Circ("purple", (150, 150), 64)
purpleCirc.circ_draw()

while True:
    pygame.display.update()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()