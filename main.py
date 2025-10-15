# Updated on 15-10-2025

import pygame
from game.game_engine import GameEngine

# Initialize pygame/Start application
pygame.init()
# Initialize sound mixer
pygame.mixer.init()

# Load sound files (make sure 'paddle_hit.wav' exists in your project directory)
paddle_hit_sound = pygame.mixer.Sound('paddle_hit.wav')
# wall_bounce_sound = pygame.mixer.Sound('wall_bounce.wav')
# score_sound = pygame.mixer.Sound('score.wav')

# Screen dimensions
WIDTH, HEIGHT = 800, 600
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Ping Pong - Pygame Version")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# Clock
clock = pygame.time.Clock()
FPS = 60



def main():
    running = True
    game_over_displayed = False
    replay_mode = False
    engine = GameEngine(WIDTH, HEIGHT)
    # Pass sound to engine
    engine.paddle_hit_sound = paddle_hit_sound
    while running:
        SCREEN.fill(BLACK)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        if not engine.game_over and not replay_mode:
            engine.handle_input()
            engine.update()
        engine.render(SCREEN)

        pygame.display.flip()
        clock.tick(FPS)

        # If game over, display winner and show replay options
        if engine.game_over and not game_over_displayed:
            pygame.display.flip()
            pygame.time.delay(1500)  # Short delay for winner message
            replay_mode = True
            game_over_displayed = True

        if replay_mode:
            # Show replay options
            font = pygame.font.SysFont("Arial", 36)
            options = ["Best of 3 (Press 3)", "Best of 5 (Press 5)", "Best of 7 (Press 7)", "Exit (ESC)"]
            for i, opt in enumerate(options):
                text = font.render(opt, True, WHITE)
                SCREEN.blit(text, (WIDTH//2 - text.get_width()//2, HEIGHT//2 + 50 + i*40))
            pygame.display.flip()

            waiting = True
            while waiting:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        running = False
                        waiting = False
                    elif event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_3:
                            engine = GameEngine(WIDTH, HEIGHT, winning_score=2)  # Best of 3 (first to 2)
                            engine.paddle_hit_sound = paddle_hit_sound
                            game_over_displayed = False
                            replay_mode = False
                            waiting = False
                        elif event.key == pygame.K_5:
                            engine = GameEngine(WIDTH, HEIGHT, winning_score=3)  # Best of 5 (first to 3)
                            engine.paddle_hit_sound = paddle_hit_sound
                            game_over_displayed = False
                            replay_mode = False
                            waiting = False
                        elif event.key == pygame.K_7:
                            engine = GameEngine(WIDTH, HEIGHT, winning_score=4)  # Best of 7 (first to 4)
                            engine.paddle_hit_sound = paddle_hit_sound
                            game_over_displayed = False
                            replay_mode = False
                            waiting = False
                        elif event.key == pygame.K_ESCAPE:
                            running = False
                            waiting = False
                clock.tick(10)

    pygame.quit()

if __name__ == "__main__":
    main()
