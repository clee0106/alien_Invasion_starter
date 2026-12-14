"""
Program Name: Neon Space Shooter - Track 2
Author: Colin Lee
Purpose: Create and display a custom neon-themed Play button.
Starter Code Links: https://github.com/RedBeard41/alien_invasion_starter
Date Updated: December 13, 2026
"""

import pygame


class Button:
    """Create a neon-themed button for the game."""

    def __init__(self, ai_game, msg):
        """Initialize the button's appearance and position."""
        self.screen = ai_game.screen
        self.screen_rect = self.screen.get_rect()

        self.width, self.height = 260, 65
        self.button_color = (10, 15, 35)
        self.border_color = (0, 255, 255)
        self.text_color = (0, 255, 255)
        self.font = pygame.font.SysFont("Arial", 36, bold=True)

        self.rect = pygame.Rect(0, 0, self.width, self.height)
        self.rect.center = self.screen_rect.center

        self._prep_msg(msg)

    def _prep_msg(self, msg):
        """Render and center the button's text."""
        self.msg_image = self.font.render(
            msg, True, self.text_color
        )
        self.msg_image_rect = self.msg_image.get_rect()
        self.msg_image_rect.center = self.rect.center

    def draw_button(self):
        """Draw the button, neon border, and text."""
        pygame.draw.rect(
            self.screen, self.button_color,
            self.rect, border_radius=12
        )

        pygame.draw.rect(
            self.screen, self.border_color,
            self.rect, width=3, border_radius=12
        )

        self.screen.blit(self.msg_image, self.msg_image_rect)