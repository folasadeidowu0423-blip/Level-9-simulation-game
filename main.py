import pygame
from pygame import draw, font, display
from random import randint

pygame.init()
screen = pygame.display.set_mode((800, 650))
display.set_caption("Sade")
myFont = font.SysFont("Algerian", 13)

ROLLS = 1000
CurrentRolls = 0




# initialyzing six bars varible
bar1 = 0
bar2 = 0
bar3 = 0
bar4 = 0
bar5 = 0
bar6 = 0


# creating a function to generate random numbers from 1 to 6
def randomNumberGenerator():
    return randint(1,6) 

# create a function that draws each bar according to its current height 
def drawBars(h1, h2, h3, h4, h5, h6):
    screen.fill("black")
    pygame.time.delay((10))
    side1 = pygame.Rect(50,0,50,h1)
    draw.rect(screen, "Red", side1)
    textSurface = myFont.render("side1", True, "white")
    screen.blit(textSurface, (50, h1+10))

    side2 = pygame.Rect(150,0,50,h2)
    draw.rect(screen, "orange", side2)
    textSurface = myFont.render("side2", True, "white")
    screen.blit(textSurface, (150, h2+10))

    side3 = pygame.Rect(250,0,50,h3)
    draw.rect(screen, "yellow", side3)
    textSurface = myFont.render("side3", True, "white")
    screen.blit(textSurface, (250, h3+10))

    side4 = pygame.Rect(350,0,50,h4)
    draw.rect(screen, "Green", side4)
    textSurface = myFont.render("side4", True, "white")
    screen.blit(textSurface, (350, h4+10))

    side5 = pygame.Rect(450,0,50,h5)
    draw.rect(screen, "blue", side5)
    textSurface = myFont.render("side5", True, "white")
    screen.blit(textSurface, (450, h5+10))

    side6 = pygame.Rect(550,0,50,h6)
    draw.rect(screen, "purple", side6)
    textSurface = myFont.render("side6", True, "white")
    screen.blit(textSurface, (550, h6+10))




while True:
    if CurrentRolls < ROLLS:
        rolls = randomNumberGenerator()
        if rolls == 1:
            bar1 = bar1 + 1
        elif rolls == 2:
            bar2 = bar2 + 1
        elif rolls == 3:
            bar3 = bar3 + 1
        elif rolls == 4:
            bar4 = bar4 + 1
        elif rolls == 5:
            bar5 = bar5 + 1
        elif rolls == 6:
            bar6 = bar6 + 1
        CurrentRolls = CurrentRolls + 1

    else:
        print("Simulation done!")
       
        display.update()
        pygame.time.wait(5000 * 2)  # Wait for 10 seconds before closing
        break
          # Draw graph and update screen
    drawBars(bar1, bar2, bar3, bar4, bar5, bar6)
    display.update()
