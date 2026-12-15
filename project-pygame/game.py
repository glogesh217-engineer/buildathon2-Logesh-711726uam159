import random
import pygame

pygame.init()

WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Catch the Stars")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)

basket = pygame.Rect(WIDTH // 2 - 40, HEIGHT - 50, 80, 20)
star = pygame.Rect(random.randint(0, WIDTH - 20), 0, 20, 20)
basket_speed = 7
star_speed = 4
score = 0
game_over = False
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if game_over and event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            score = 0
            star_speed = 4
            star.x = random.randint(0, WIDTH - star.width)
            star.y = 0
            game_over = False

    if not game_over:
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            basket.x -= basket_speed
        if keys[pygame.K_RIGHT]:
            basket.x += basket_speed
        basket.clamp_ip(screen.get_rect())

        star.y += star_speed
        if star.colliderect(basket):
            score += 1
            star.x = random.randint(0, WIDTH - star.width)
            star.y = 0
            star_speed = min(star_speed + 0.3, 12)
        elif star.top > HEIGHT:
            game_over = True

    screen.fill((20, 24, 45))
    pygame.draw.rect(screen, (90, 180, 255), basket, border_radius=6)
    pygame.draw.circle(screen, (255, 220, 70), star.center, 10)

    score_text = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(score_text, (15, 15))

    if game_over:
        message = font.render("Game over! Press SPACE to restart", True, (255, 120, 120))
        screen.blit(message, message.get_rect(center=(WIDTH // 2, HEIGHT // 2)))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()