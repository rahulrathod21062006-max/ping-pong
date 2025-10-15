
import pygame
import random

class Ball:
    def __init__(self, x, y, width, height, screen_width, screen_height):
        self.original_x = x
        self.original_y = y
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.velocity_x = random.choice([-5, 5])
        self.velocity_y = random.choice([-3, 3])

    def move(self, player=None, ai=None):
        # Move in small steps to prevent tunneling
        steps = max(abs(int(self.velocity_x)), abs(int(self.velocity_y)), 1)
        for _ in range(steps):
            self.x += self.velocity_x / steps
            self.y += self.velocity_y / steps

            # Wall collision
            if self.y <= 0 or self.y + self.height >= self.screen_height:
                self.velocity_y *= -1

            # Paddle collision (continuous check)
            if player and self.rect().colliderect(player.rect()):
                self.x = player.x + player.width  # Prevent sticking
                self.velocity_x *= -1
                return 'player'
            if ai and self.rect().colliderect(ai.rect()):
                self.x = ai.x - self.width  # Prevent sticking
                self.velocity_x *= -1
                return 'ai'
        return None

    def check_collision(self, player, ai):
        # No longer needed; handled in move()
        return False

    def check_collision(self, player, ai):
        hit = False
        if self.rect().colliderect(player.rect()):
            self.x = player.x + player.width  # Prevent sticking
            self.velocity_x = abs(self.velocity_x)
            hit = True
        elif self.rect().colliderect(ai.rect()):
            self.x = ai.x - self.width  # Prevent sticking
            self.velocity_x = -abs(self.velocity_x)
            hit = True
        return hit

    def reset(self):
        self.x = self.original_x
        self.y = self.original_y
        self.velocity_x = random.choice([-5, 5])
        self.velocity_y = random.choice([-3, 3])
        self.velocity_y = random.choice([-3, 3])
        # Ball reset for new round

    def rect(self):
        return pygame.Rect(int(self.x), int(self.y), self.width, self.height)
