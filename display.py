import sys
from quote_display import Quote
from buttons import stop_button, next_button

import pygame

W, L = 500, 300
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

pygame.init()
pygame.font.init()

def window_display():
    window = pygame.display.set_mode((W, L))

    quote_display = Quote(window)
    quote_display.downloading_quote()

    while True:
        window.fill(BLACK)
        quote_display.display()
        next_button_position = next_button(window)
        stop_button_position = stop_button(window)

        pygame.display.flip()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                if next_button_position.collidepoint(event.pos):
                    quote_display.downloading_quote()
                if stop_button_position.collidepoint(event.pos):
                    sys.exit()


window_display()