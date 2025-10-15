
import pygame
from .paddle import Paddle
from .ball import Ball

# Game Engine

WHITE = (255, 255, 255)

class GameEngine:
    def __init__(self, width, height, winning_score=5):
        self.width = width
        self.height = height
        self.paddle_width = 10
        self.paddle_height = 100

        self.player = Paddle(10, height // 2 - 50, self.paddle_width, self.paddle_height)
        self.ai = Paddle(width - 20, height // 2 - 50, self.paddle_width, self.paddle_height)
        self.ball = Ball(width // 2, height // 2, 7, 7, width, height)

        self.player_score = 0
        self.ai_score = 0
        self.font = pygame.font.SysFont("Arial", 30)
        self.winning_score = winning_score
        self.game_over = False
        self.winner = None
        self.paddle_hit_sound = None  # To be set from main.py

    def handle_input(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            self.player.move(-10, self.height)
        if keys[pygame.K_s]:
            self.player.move(10, self.height)


    def update(self):
        if self.game_over:
            return
        hit = self.ball.move(self.player, self.ai)

        # Play sound on paddle hit
        if hit and self.paddle_hit_sound:
            self.paddle_hit_sound.play()
        # Wall bounce and score sounds can be added similarly

        if self.ball.x <= 0:
            self.ai_score += 1
            self.ball.reset()
            # Uncomment to play: score_sound.play()
        elif self.ball.x >= self.width:
            self.player_score += 1
            self.ball.reset()
            # Uncomment to play: score_sound.play()

        self.ai.auto_track(self.ball, self.height)
        self.check_game_over()

    def check_game_over(self):
        if self.player_score >= self.winning_score:
            self.game_over = True
            self.winner = "Player"
        elif self.ai_score >= self.winning_score:
            self.game_over = True
            self.winner = "AI"

    def render(self, screen):
        # Draw paddles and ball
        pygame.draw.rect(screen, WHITE, self.player.rect())
        pygame.draw.rect(screen, WHITE, self.ai.rect())
        pygame.draw.ellipse(screen, WHITE, self.ball.rect())
        pygame.draw.aaline(screen, WHITE, (self.width//2, 0), (self.width//2, self.height))

        # Draw score
        player_text = self.font.render(str(self.player_score), True, WHITE)
        ai_text = self.font.render(str(self.ai_score), True, WHITE)
        screen.blit(player_text, (self.width//4, 20))
        screen.blit(ai_text, (self.width * 3//4, 20))

        # Game over screen
        if self.game_over:
            msg = f"{self.winner} Wins!"
            over_font = pygame.font.SysFont("Arial", 60)
            over_text = over_font.render(msg, True, WHITE)
            screen.blit(over_text, (self.width//2 - over_text.get_width()//2, self.height//2 - over_text.get_height()//2))
