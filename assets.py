import pygame

def load_image(path):
    # Loads image with transparency
    return pygame.image.load(path).convert_alpha()

def load_assets():
    assets = {}
    # Load custom background image
    assets["bg"] = load_image("assets/menu_bg.png")    # 800x600 PNG

    # Load custom button images (all 100x100 PNG with transparency)
    assets["start_btn"] = load_image("assets/start_btn.png")
    assets["pause_btn"] = load_image("assets/pause_btn.png")
    assets["resume_btn"] = load_image("assets/resume_btn.png")

    # Use a blocky/arcade style font, or fallback to Arial if unavailable
    try:
        assets["font"] = pygame.font.Font("assets/geometry_dash_font.ttf", 48)
    except Exception:
        assets["font"] = pygame.font.SysFont('Arial', 48)

    return assets