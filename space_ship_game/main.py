import os
import pygame
import sys
import random

pygame.init()
pygame.mixer.init()

# ================== PATH ==================
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
RESOURCE = lambda f: os.path.join(SCRIPT_DIR, "resources", f)

# ================== SCREEN ==================
WIDTH, HEIGHT = 720, 540
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("🚀 Lái tàu vũ trụ")

clock = pygame.time.Clock()

# ================== LOAD ==================
ship_img = pygame.image.load(RESOURCE("rocketship.png"))
meteor_img = pygame.image.load(RESOURCE("meteoroid.png"))

bg_img = pygame.image.load(RESOURCE("bg_galaxy.png"))
bg_img = pygame.transform.scale(bg_img, (WIDTH, HEIGHT))

ship_sound = pygame.mixer.Sound(RESOURCE("explosion.wav"))
magic_sound = pygame.mixer.Sound(RESOURCE("Magic Spell.wav"))

# ================== STAR ==================
star_img = pygame.Surface((40, 40), pygame.SRCALPHA)
points = [(20,0),(25,15),(39,15),(28,24),(32,39),
          (20,30),(8,39),(12,24),(1,15),(15,15)]
pygame.draw.polygon(star_img, (255,255,0), points)

# ================== TEXT ==================
def draw_text(text, size, color, x, y):
    font = pygame.font.SysFont("Arial", size, bold=True)
    render = font.render(text, True, color)
    screen.blit(render, (x, y))

# ================== GLOBALS ==================
meteors = []
star_x = 0
star_y = 0
score = 0
lives = 3
game_over = False

# ================== RESET ==================
def reset_game():
    global ship_x, ship_y, velocity_x, velocity_y
    global meteors, star_x, star_y, score, lives, game_over

    ship_x = WIDTH//2
    ship_y = HEIGHT - 80

    velocity_x = 0
    velocity_y = 0

    # 🔥 TĂNG SỐ LƯỢNG + RANDOM VỊ TRÍ & TỐC ĐỘ
    meteors = []
    for _ in range(5):   # nhiều hơn
        meteors.append([
            random.randint(0, WIDTH-60),
            random.randint(-500, 0),   # spawn rải rác
            random.uniform(2, 4)       # nhanh hơn chút
        ])

    star_x = random.randint(0, WIDTH-40)
    star_y = 0

    score = 0
    lives = 3
    game_over = False

reset_game()

# ================== LOOP ==================
while True:
    clock.tick(60)

    # ===== EVENT =====
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_LEFT, pygame.K_a):
                velocity_x = -5
            if event.key in (pygame.K_RIGHT, pygame.K_d):
                velocity_x = 5
            if event.key in (pygame.K_UP, pygame.K_w):
                velocity_y = -5
            if event.key in (pygame.K_DOWN, pygame.K_s):
                velocity_y = 5

            if event.key == pygame.K_SPACE and game_over:
                reset_game()

            if event.key == pygame.K_ESCAPE:
                pygame.quit()
                sys.exit()

        if event.type == pygame.KEYUP:
            velocity_x = 0
            velocity_y = 0

    # ===== UPDATE =====
    if not game_over:
        ship_x += velocity_x
        ship_y += velocity_y

        ship_x = max(0, min(ship_x, WIDTH - ship_img.get_width()))
        ship_y = max(0, min(ship_y, HEIGHT - ship_img.get_height()))

        ship_rect = ship_img.get_rect(topleft=(ship_x, ship_y))

        # ===== METEOR =====
        for m in meteors:
            m[1] += m[2]

            meteor_rect = meteor_img.get_rect(topleft=(m[0], m[1]))

            if ship_rect.colliderect(meteor_rect):
                lives -= 1
                ship_sound.play()
                m[1] = random.randint(-300, 0)
                m[0] = random.randint(0, WIDTH-60)

            if m[1] > HEIGHT:
                m[1] = random.randint(-300, 0)
                m[0] = random.randint(0, WIDTH-60)
                score += 1

        # ===== STAR =====
        star_y += 2

        if star_y > HEIGHT:
            star_y = 0
            star_x = random.randint(0, WIDTH-40)

        star_rect = star_img.get_rect(topleft=(star_x, star_y))

        if ship_rect.colliderect(star_rect):
            score += 5
            magic_sound.play()
            star_y = 0
            star_x = random.randint(0, WIDTH-40)

        if lives <= 0:
            game_over = True

    # ===== DRAW =====
    screen.blit(bg_img, (0, 0))

    # sao rơi
    screen.blit(star_img, (star_x, star_y))

    # tàu
    if not game_over:
        screen.blit(ship_img, (ship_x, ship_y))

    # meteor
    for m in meteors:
        screen.blit(meteor_img, (m[0], m[1]))

    # UI
    draw_text(f"Score: {score}", 26, (0, 255, 200), 10, 10)
    draw_text(f"Lives: {lives}", 26, (255, 100, 100), 10, 40)

    # GAME OVER
    if game_over:
        draw_text("GAME OVER", 60, (255, 0, 0), 200, 200)
        draw_text("Press SPACE to Restart", 24, (255, 255, 255), 220, 270)
        draw_text("ESC to Quit", 24, (200, 200, 200), 260, 320)

    pygame.display.update()