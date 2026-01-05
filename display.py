import sys
from downloading_quotes import getting_quotes

import pygame

W, L = 500, 300
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

pygame.init()
pygame.font.init()
def window_display():
    window = pygame.display.set_mode((W, L))
    font = pygame.font.Font(None, 30)
    quote, author = getting_quotes()
    words_in_quote = quote.split()
    current_line = ""
    test_line = ""
    lines = []
    for word in words_in_quote:
        test_line += " " + word
        if font.size(test_line)[0] < (W - 30):
            current_line = test_line
        else:
            lines.append(current_line)
            test_line = word
            current_line = word
    lines.append(current_line)

    author_display = font.render(author, True, WHITE)

    while True:
        window.fill(BLACK)
        for i, line in enumerate(lines):
            quote_display = font.render(line, True, WHITE)
            window.blit(quote_display, ((W - quote_display.get_width() - 15) / 2, 20 + i * 30))
        window.blit(author_display, ((W - author_display.get_width() - 15) / 2, len(lines) * 30 + 40))
        pygame.display.flip()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()

window_display()