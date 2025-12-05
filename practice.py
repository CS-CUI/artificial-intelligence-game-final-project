import pygame
from sys import exit

pygame.init()

screen = pygame.display.set_mode((800, 400))
pygame.display.set_caption("City Navigator")
clock = pygame.time.Clock()

test_font = pygame.font.Font('font/Pixeltype.ttf', 50) #(font type, font size)

'''test_surface = pygame.Surface((100, 200))
test_surface.fill('Red')'''

sky_surface = pygame.image.load('graphics/Sky.png').convert() #any graphical image requires its own surface
ground_surface = pygame.image.load('graphics/ground.png').convert()
text_surface = test_font.render("My game", False, 'Black').convert_alpha() #(text, AA, color) , AA-> Anti Aliasing(smooth the edges of the text)

snail_surface = pygame.image.load('graphics/snail/snail1.png')
snail_x_position = 600

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()


    screen.blit(sky_surface, (0, 0)) #block image transfer(put one surface on another)
    screen.blit(ground_surface, (0, 300))
    screen.blit(text_surface, (300, 50))

    
    snail_x_position -= 5
    if snail_x_position < 0:
        snail_x_position = 800
    screen.blit(snail_surface, (snail_x_position, 250))

    pygame.display.update()
    clock.tick(60) #frame rate#should not run faster than 60 times per second

#Two Types of Surface
#Display surface must be unique and always visible