import pygame
import sys

# =====================
# 初期化
# =====================
pygame.init()
pygame.display.set_caption("Geometry Dash - Fan Game")

# ウィンドウサイズ（ウィンドウモード用）
WINDOW_WIDTH = 900
WINDOW_HEIGHT = 500

# フルスク状態
is_fullscreen = False

screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
clock = pygame.time.Clock()

# =====================
# 色
# =====================
CYAN = (0, 255, 255)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 80, 80)

# =====================
# プレイヤー
# =====================
player_size = 40
player_x = 120
player_y = 0
player_vel_y = 0
gravity = 1.1
jump_power = -16
on_ground = False

# =====================
# 地面
# =====================
ground_height = 80

# =====================
# ゲーム状態
# =====================
STATE_MENU = "menu"
STATE_GAME = "game"

game_state = STATE_MENU

font = pygame.font.SysFont("arialblack", 40)
small_font = pygame.font.SysFont("arial", 24)

# =====================
# フルスク切り替え
# =====================
def toggle_fullscreen():
    global screen, is_fullscreen
    is_fullscreen = not is_fullscreen
    if is_fullscreen:
        screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
    else:
        screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))

# =====================
# リセット
# =====================
def reset_game():
    global player_y, player_vel_y
    player_y = 0
    player_vel_y = 0

# =====================
# メインループ
# =====================
running = True
while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # キー入力
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_F11:
                toggle_fullscreen()

            if event.key == pygame.K_ESCAPE:
                if game_state == STATE_GAME:
                    game_state = STATE_MENU
                else:
                    running = False

            if event.key == pygame.K_SPACE and game_state == STATE_GAME:
                if on_ground:
                    player_vel_y = jump_power

        # マウスクリック
        if event.type == pygame.MOUSEBUTTONDOWN:
            if game_state == STATE_GAME and on_ground:
                player_vel_y = jump_power

    # =====================
    # メニュー画面
    # =====================
    if game_state == STATE_MENU:
        screen.fill(BLACK)

        title = font.render("GEOMETRY DASH", True, CYAN)
        start = small_font.render("CLICK or SPACE TO START", True, WHITE)
        f11 = small_font.render("F11 : FULLSCREEN", True, WHITE)
        esc = small_font.render("ESC : EXIT", True, WHITE)

        screen.blit(title, (screen.get_width() // 2 - title.get_width() // 2, 120))
        screen.blit(start, (screen.get_width() // 2 - start.get_width() // 2, 220))
        screen.blit(f11, (screen.get_width() // 2 - f11.get_width() // 2, 260))
        screen.blit(esc, (screen.get_width() // 2 - esc.get_width() // 2, 300))

        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE] or pygame.mouse.get_pressed()[0]:
            reset_game()
            game_state = STATE_GAME

    # =====================
    # ゲーム画面
    # =====================
    elif game_state == STATE_GAME:
        screen.fill((30, 30, 30))

        # 地面
        pygame.draw.rect(
            screen,
            (50, 50, 50),
            (0, screen.get_height() - ground_height, screen.get_width(), ground_height),
        )

        # 重力
        player_vel_y += gravity
        player_y += player_vel_y

        # 接地判定
        if player_y + player_size >= screen.get_height() - ground_height:
            player_y = screen.get_height() - ground_height - player_size
            player_vel_y = 0
            on_ground = True
        else:
            on_ground = False

        # プレイヤー
        pygame.draw.rect(
            screen,
            CYAN,
            (player_x, player_y, player_size, player_size),
        )

    pygame.display.flip()

pygame.quit()
sys.exit()