import pygame
pygame.init()
screen=pygame.display.set_mode((700,800))
pygame.display.set_caption("Pygame basic")
pygame.display.flip()
running=True
while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.display.flip()
pygame.quit()
