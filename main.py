import pygame

pygame.init()

screen = pygame.display.set_mode((800,800))

black = (0,0,0) 
white = (255,255,255)
red = (255,0,0)
green = (0,255,0)
blue = (0,0,255)

screen.fill(red)

class Rect():
    #init function gets caled when an object is created.
    def __init__(self, color, dimension):
        self.color = color
        self.dimension = dimension
        self.screen = screen

    def rect_draw(self):
        self.draw_rect = pygame.draw.rect(self.screen, self.color, self.dimension)

#objects

greenRect = Rect(green, (50,20,100,120))
#object_name.function()
greenRect.rect_draw()
blueRect = Rect(blue, (300, 350, 150, 110))
blueRect.rect_draw()

blackRect = Rect(black, (500, 720, 280, 50))
blackRect.rect_draw()

whiteRect = Rect(white, (385, 487, 60, 300))
whiteRect.rect_draw()

purpleRect = Rect("purple", (150, 150, 40, 40))
purpleRect.rect_draw()













while True:
    pygame.display.update()
    for event in pygame.event.get():
        if event.type == pygame.QUIT: #close button
            pygame.quit()

