from downloading_quotes import getting_quotes
import pygame


WHITE = (255, 255, 255)
W, L = 500, 300

class Quote:
    def __init__(self, window):
        self.quote_font = pygame.font.Font("fonts\SpecialElite.ttf", 26)
        self.author_font = pygame.font.Font("fonts\Heart Breaking Bad.otf", 27)
        self.window = window

    def downloading_quote(self):
        self.quote, self.author = getting_quotes()
        self.words_in_quote = self.quote.split()

    def display(self):
        current_line = ""
        test_line = ""
        lines = []
        for word in self.words_in_quote:
            test_line += " " + word
            if self.quote_font.size(test_line)[0] < (W - 30):
                current_line = test_line
            else:
                lines.append(current_line)
                test_line = word
                current_line = word
        lines.append(current_line)

        author_display = self.author_font.render(self.author, True, WHITE)

        for i, line in enumerate(lines):
            quote_display = self.quote_font.render(line, True, WHITE)
            self.window.blit(quote_display, ((W - quote_display.get_width() - 15) / 2, 40 + i * 30))
        self.window.blit(author_display, ((W - author_display.get_width() - 15) / 2, len(lines) * 30 + 70))