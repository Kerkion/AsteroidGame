import sys
from asteroid import Asteroid
import pygame
from logger import log_state,log_event
from leaderboard import add_score, load_leaderboard
from constants import SCREEN_HEIGHT,SCREEN_WIDTH,ASTEROID_MIN_RADIUS
from player import Player
from asteroidfield import AsteroidField
from shot import Shot

def show_game_over(screen, clock, font, score: int) -> None:
    title_font = pygame.font.Font(None, 64)
    player_name = ""
    saved = False
    entries = load_leaderboard()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            if event.type == pygame.KEYDOWN:
                if not saved:
                    if event.key == pygame.K_RETURN:
                        entries = add_score(player_name, score)
                        saved = True
                    elif event.key == pygame.K_BACKSPACE:
                        player_name = player_name[:-1]
                    elif len(player_name) < 10 and event.unicode.isprintable() and event.unicode != " ":
                        player_name += event.unicode.upper()
                else:
                    if event.key in (pygame.K_RETURN, pygame.K_ESCAPE, pygame.K_q):
                        return

        screen.fill("black")

        title_surf = title_font.render("GAME OVER", True, "white")
        score_surf = font.render(f"Final Score: {score}", True, "green")
        screen.blit(title_surf, title_surf.get_rect(center=(SCREEN_WIDTH / 2, 100)))
        screen.blit(score_surf, score_surf.get_rect(center=(SCREEN_WIDTH / 2, 160)))

        if not saved:
            prompt_surf = font.render(f"Enter Name: {player_name}_", True, "white")
            hint_surf = font.render("Press ENTER to save score", True, "gray")
            screen.blit(prompt_surf, prompt_surf.get_rect(center=(SCREEN_WIDTH / 2, 230)))
            screen.blit(hint_surf, hint_surf.get_rect(center=(SCREEN_WIDTH / 2, 275)))
        else:
            header_surf = font.render("TOP 5 LEADERBOARD", True, "white")
            screen.blit(header_surf, header_surf.get_rect(center=(SCREEN_WIDTH / 2, 225)))

            for idx, entry in enumerate(entries, start=1):
                line = f"{idx}. {entry['name']:<10}  {entry['score']}"
                row_surf = font.render(line, True, "white")
                screen.blit(row_surf, row_surf.get_rect(center=(SCREEN_WIDTH / 2, 265 + idx * 36)))

            exit_surf = font.render("Press ENTER or ESC to exit", True, "gray")
            screen.blit(exit_surf, exit_surf.get_rect(center=(SCREEN_WIDTH / 2, 500)))

        pygame.display.flip()
        clock.tick(60)


def main():
    pygame.init()
    clock = pygame.time.Clock()
    dt = 0.0

    screen=pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids,updatable,drawable)
    AsteroidField.containers = (updatable,)
    Shot.containers =(shots,updatable,drawable)

    player_1 = Player(SCREEN_WIDTH /2,SCREEN_HEIGHT /2)
    asteroid_field = AsteroidField()
    score = 0
    font = pygame.font.Font(None,36)

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        updatable.update(dt)
        for asteroid in asteroids:
            if(asteroid.collides_with(player_1)):
                log_event("player_hit")
                print(f"Game over! Final score: {score}")
                show_game_over(screen, clock, font, score)
                sys.exit()

            for shot in shots:
                if asteroid.collides_with(shot):
                    log_event("asteroid_shot")
                    shot.kill()
                    asteroid.split()
                    if asteroid.radius <= ASTEROID_MIN_RADIUS:
                        score += 30
                    elif asteroid.radius <= ASTEROID_MIN_RADIUS * 2:
                        score += 15
                    else:
                        score += 5
                    break

        screen.fill("black")
        for item in drawable:
            item.draw(screen)

        score_surf = font.render(f"Score: {score}",True,"green")
        screen.blit(score_surf,(16,16))

        pygame.display.flip()
        dt = clock.tick(60) / 1000


    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")


if __name__ == "__main__":
    main()
