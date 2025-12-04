import pygame
from assets import load_assets

pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Bomber_Man_Home_Menu")

assets = load_assets()
clock = pygame.time.Clock()

MENU, RUNNING, PAUSED = 0, 1, 2
game_state = MENU

def draw_menu():
    # Draw background image
    screen.blit(assets["bg"], (0, 0))
    title = assets["font"].render("BOMBER MAN", True, (20, 250, 245))
    screen.blit(title, (WIDTH//2 - title.get_width()//2, 70))

    # Draw custom PNG button images
    screen.blit(assets["start_btn"], (WIDTH//2 - 160, HEIGHT//2 - 50))
    start_rect = pygame.Rect(WIDTH//2 - 160, HEIGHT//2 - 50, 100, 100)
    screen.blit(assets["pause_btn"], (WIDTH//2, HEIGHT//2 - 50))
    pause_rect = pygame.Rect(WIDTH//2, HEIGHT//2 - 50, 100, 100)
    screen.blit(assets["resume_btn"], (WIDTH//2 + 160, HEIGHT//2 - 50))
    resume_rect = pygame.Rect(WIDTH//2 + 160, HEIGHT//2 - 50, 100, 100)

    # Labels (for clarity)
    start_label = assets["font"].render("Start", True, (0,0,0))
    screen.blit(start_label, (WIDTH//2 - 160, HEIGHT//2 + 60))
    pause_label = assets["font"].render("Pause", True, (0,0,0))
    screen.blit(pause_label, (WIDTH//2, HEIGHT//2 + 60))
    resume_label = assets["font"].render("Resume", True, (0,0,0))
    screen.blit(resume_label, (WIDTH//2 + 160, HEIGHT//2 + 60))
    return start_rect, pause_rect, resume_rect

def draw_game():
    # Fill with a solid color; optionally use another background image if desired
    screen.fill((30,30,60))
    gameplay_text = assets["font"].render("Playing!", True, (255,255,255))
    screen.blit(gameplay_text, (WIDTH//2 - gameplay_text.get_width()//2, HEIGHT//2 - 60))
    pause_btn = assets["pause_btn"]
    screen.blit(pause_btn, (WIDTH-120, 40))
    pause_rect = pygame.Rect(WIDTH-120, 40, 100, 100)
    return pause_rect

def draw_paused():
    screen.fill((80,80,140))
    paused_text = assets["font"].render("Paused", True, (255,255,0))
    screen.blit(paused_text, (WIDTH//2 - paused_text.get_width()//2, HEIGHT//2 - 100))
    resume_btn = assets["resume_btn"]
    screen.blit(resume_btn, (WIDTH//2 - 50, HEIGHT//2))
    resume_rect = pygame.Rect(WIDTH//2 - 50, HEIGHT//2, 100, 100)
    return resume_rect

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            pos = pygame.mouse.get_pos()
            if game_state == MENU:
                start_rect, pause_rect, resume_rect = draw_menu()
                if start_rect.collidepoint(pos):
                    game_state = RUNNING
                elif pause_rect.collidepoint(pos):
                    game_state = PAUSED
                elif resume_rect.collidepoint(pos):
                    game_state = RUNNING
            elif game_state == RUNNING:
                pause_rect = draw_game()
                if pause_rect.collidepoint(pos):
                    game_state = PAUSED
            elif game_state == PAUSED:
                resume_rect = draw_paused()
                if resume_rect.collidepoint(pos):
                    game_state = RUNNING

    # Draw current state
    if game_state == MENU:
        draw_menu()
    elif game_state == RUNNING:
        draw_game()
    elif game_state == PAUSED:
        draw_paused()

    pygame.display.flip()
    clock.tick(60)

pygame.quit()