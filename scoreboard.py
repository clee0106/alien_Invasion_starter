"""
Program Name: Neon Space Shooter - Track 2
Author: Colin Lee
Purpose: Display the custom neon HUD, including score,
high score, level, and remaining lives.
Starter Code Links: https://github.com/clee0106/alien_Invasion_starter/pull/4
Date Updated: December 12, 2026
"""

import pygame
from pygame.sprite import Group
from ship import Ship


class Scoreboard:
    """Display scoring information using a neon-themed HUD."""

    def __init__(self, ai_game):
        """Initialize the scoreboard and its appearance."""
        self.ai_game = ai_game
        self.screen = ai_game.screen
        self.screen_rect = self.screen.get_rect()
        self.settings = ai_game.settings
        self.stats = ai_game.stats

        self.text_color = (0, 255, 255)
        self.panel_color = (10, 15, 35)
        self.font = pygame.font.SysFont("Arial", 24, bold=True)

        self.prep_score()
        self.prep_high_score()
        self.prep_level()
        self.prep_ships()

    def prep_score(self):
        """Render the player's current score."""
        score_str = f"Score: {self.stats.score:,}"
        self.score_image = self.font.render(
            score_str, True, self.text_color
        )

        self.score_rect = self.score_image.get_rect()
        self.score_rect.right = self.screen_rect.right - 20
        self.score_rect.top = 15

    def prep_high_score(self):
        """Render the highest score achieved."""
        high_score_str = f"High Score: {self.stats.high_score:,}"

        self.high_score_image = self.font.render(
            high_score_str, True, self.text_color
        )

        self.high_score_rect = self.high_score_image.get_rect()
        self.high_score_rect.centerx = self.screen_rect.centerx
        self.high_score_rect.top = 15

    def check_high_score(self):
        """Check whether the player has achieved a new high score."""
        if self.stats.score > self.stats.high_score:
            self.stats.high_score = self.stats.score
            self.prep_high_score()

    def prep_level(self):
        """Render the player's current level."""
        level_str = f"Level: {self.stats.level}"

        self.level_image = self.font.render(
            level_str, True, self.text_color
        )

        self.level_rect = self.level_image.get_rect()
        self.level_rect.right = self.screen_rect.right - 20
        self.level_rect.top = 48

    def prep_ships(self):
        """Create smaller ship icons representing remaining lives."""
        self.ships = Group()

        self.lives_image = self.font.render(
            "Lives:", True, self.text_color
        )
        self.lives_rect = self.lives_image.get_rect()
        self.lives_rect.topleft = (20, 15)

        for ship_number in range(self.stats.ships_left):
            ship = Ship(self.ai_game)

            ship.image = pygame.transform.smoothscale(
                ship.image, (40, 28)
            )
            ship.rect = ship.image.get_rect()

            ship.rect.x = 20 + ship_number * 48
            ship.rect.y = 45
            self.ships.add(ship)

    def show_score(self):
        """Draw the neon HUD and all scoring information."""
        pygame.draw.rect(
            self.screen,
            self.panel_color,
            (0, 0, self.screen_rect.width, 85)
        )

        pygame.draw.line(
            self.screen,
            self.text_color,
            (0, 85),
            (self.screen_rect.width, 85),
            2
        )

        self.screen.blit(self.score_image, self.score_rect)
        self.screen.blit(self.high_score_image, self.high_score_rect)
        self.screen.blit(self.level_image, self.level_rect)
        self.screen.blit(self.lives_image, self.lives_rect)
        self.ships.draw(self.screen)