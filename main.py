import pygame
import os
import sys

# --- Seaded ---
SCREEN_WIDTH = 640
SCREEN_HEIGHT = 480
FPS = 60

BALL_SIZE = 20
PADDLE_WIDTH = 120
PADDLE_HEIGHT = 20

BALL_SPEED_X = 4
BALL_SPEED_Y = 4
PADDLE_SPEED = 7

START_DELAY = 30000  # 30 sekundit millisekundites

BG_COLOR = (150, 200, 245)
TEXT_COLOR = (20, 20, 20)

pygame.init()

# --- heli (valikuline) ---
audio_enabled = True
try:
    pygame.mixer.init()
except:
    audio_enabled = False

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("PingPong")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)
big_font = pygame.font.SysFont(None, 56)

# --- muusika ---
if audio_enabled and os.path.exists("music.mp3"):
    pygame.mixer.music.load("music.mp3")
    pygame.mixer.music.set_volume(0.4)
    pygame.mixer.music.play(-1)

# --- pildid ---
def load_image(filename, size):
    if os.path.exists(filename):
        image = pygame.image.load(filename).convert_alpha()
        image = pygame.transform.scale(image, size)
        return image
    return None

ball_img = load_image("ball-1.png", (BALL_SIZE, BALL_SIZE))
paddle_img = load_image("pad.png", (PADDLE_WIDTH, PADDLE_HEIGHT))

# --- objektid ---
ball = pygame.Rect(
    SCREEN_WIDTH // 2 - BALL_SIZE // 2,
    SCREEN_HEIGHT // 2 - BALL_SIZE // 2,
    BALL_SIZE,
    BALL_SIZE
)

paddle = pygame.Rect(
    SCREEN_WIDTH // 2 - PADDLE_WIDTH // 2,
    int(SCREEN_HEIGHT / 1.5),
    PADDLE_WIDTH,
    PADDLE_HEIGHT
)

ball_speed_x = BALL_SPEED_X
ball_speed_y = BALL_SPEED_Y

score = 0
game_over = False

# --- alguse taimer ---
start_time = pygame.time.get_ticks()
game_started = False

running = True
while running:
    clock.tick(FPS)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    # --- aluse liikumine ---
    if keys[pygame.K_LEFT]:
        paddle.x -= PADDLE_SPEED
    if keys[pygame.K_RIGHT]:
        paddle.x += PADDLE_SPEED

    # piirid
    if paddle.left < 0:
        paddle.left = 0
    if paddle.right > SCREEN_WIDTH:
        paddle.right = SCREEN_WIDTH

    # --- 30 sekundi ooteaeg ---
    current_time = pygame.time.get_ticks()
    if not game_started:
        if current_time - start_time > START_DELAY:
            game_started = True

    # --- palli liikumine alles pärast ooteaega ---
    if game_started and not game_over:

        ball.x += ball_speed_x
        ball.y += ball_speed_y

        # seinad
        if ball.left <= 0 or ball.right >= SCREEN_WIDTH:
            ball_speed_x *= -1

        if ball.top <= 0:
            ball_speed_y *= -1

        # alus
        if ball.colliderect(paddle) and ball_speed_y > 0:
            ball.bottom = paddle.top
            ball_speed_y *= -1
            score += 1

        # alumine äär
        if ball.bottom >= SCREEN_HEIGHT:
            game_over = True

    # --- joonistamine ---
    screen.fill(BG_COLOR)

    if paddle_img:
        screen.blit(paddle_img, paddle)
    else:
        pygame.draw.rect(screen, (139, 69, 19), paddle)

    if ball_img:
        screen.blit(ball_img, ball)
    else:
        pygame.draw.ellipse(screen, (255, 170, 50), ball)

    score_text = font.render(f"Skoor: {score}", True, TEXT_COLOR)
    screen.blit(score_text, (10, 10))

    # --- alguse tekst ---
    if not game_started:
        remaining = 30 - (current_time - start_time) // 1000
        start_text = font.render(f"Algab {remaining}", True, (0,0,0))
        screen.blit(start_text, (SCREEN_WIDTH//2 - 50, SCREEN_HEIGHT//2))

    # --- game over ---
    if game_over:
        text = big_font.render("GAME OVER", True, (0,0,0))
        screen.blit(text, (SCREEN_WIDTH//2 - 120, SCREEN_HEIGHT//2))

    pygame.display.flip()

pygame.quit()
sys.exit()
