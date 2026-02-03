import pygame

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

pygame.init()
pygame.font.init()

def stop_button(window):
    stop_rect = pygame.Rect(160, 230, 70, 50)
    font = pygame.font.Font("fonts\Montserrat-Bold.ttf", 23)
    text_surf = font.render("STOP", True, BLACK)
    text_rect = text_surf.get_rect(center=stop_rect.center)

    pygame.draw.rect(window, WHITE, stop_rect)
    window.blit(text_surf, text_rect)

    return stop_rect

def next_button(window):
    next_rect = pygame.Rect(270, 230, 70, 50)
    font = pygame.font.Font("fonts\Montserrat-Bold.ttf", 23)
    text_surf = font.render("NEXT", True, BLACK)
    text_rect = text_surf.get_rect(center=next_rect.center)

    pygame.draw.rect(window, WHITE, next_rect)
    window.blit(text_surf, text_rect)

    return next_rect