
"""
Program Name: Neon Space Shooter - Track 2
Author: Colin Lee
Purpose: Run the game, manage player controls, custom alien
fleets, scoring, game states, and audiovisual explosion effects.
Starter Code Links: https://github.com/RedBeard41/alien_invasion_starter
Project Repository: https://github.com/clee0106/alien_Invasion_starter/tree/track_2_assets
Date Updated: December 12, 2026
"""

import sys
import pygame
from settings import Settings
from ship import Ship
from bullet import Bullet
from alien import Alien
from time import sleep
from game_stats import GameStats
from button import Button
from scoreboard import Scoreboard
from pathlib import Path
from explosion import Explosion


class AlienInvasion:
    """Overall class to manage game assets and behavior."""

    def __init__(self):
        """Initialize the game and create game resources."""
        pygame.init()
        self.clock = pygame.time.Clock()
        self.settings = Settings()

        self.screen = pygame.display.set_mode(
            (self.settings.screen_width, self.settings.screen_height)
        )
        pygame.display.set_caption("Neon Space Shooter - Track 2")

        background_path = Path(__file__).resolve().parent / "Assets" / "images" / "Starbasesnow.png"
        self.background = pygame.image.load(str(background_path)).convert()
        self.background = pygame.transform.scale(
            self.background,
            (self.settings.screen_width, self.settings.screen_height)
        )

        # Load custom laser sound.
        laser_sound_path = Path(__file__).resolve().parent / "Assets" / "sound" / "laser.mp3"
        self.laser_sound = pygame.mixer.Sound(str(laser_sound_path))
        self.laser_sound.set_volume(0.3)

        # Load custom explosion sound.
        explosion_sound_path = Path(__file__).resolve().parent / "Assets" / "sound" / "explosion.mp3"
        self.explosion_sound = pygame.mixer.Sound(str(explosion_sound_path))
        self.explosion_sound.set_volume(0.3)

        # Initialize game statistics and HUD.
        self.stats = GameStats(self)
        self.sb = Scoreboard(self)

        self.ship = Ship(self)
        self.bullets = pygame.sprite.Group()

        # Initialize the custom alien fleet.
        self.aliens = pygame.sprite.Group()
        self._create_fleet()

        # Store active explosion animations.
        self.explosions = pygame.sprite.Group()

        # Wait for the player to click Play.
        self.game_active = False
        self.play_button = Button(self, "Play")

    def run_game(self):
        """Run the main game loop."""
        while True:
            self._check_events()

            if self.game_active:
                self.ship.update()
                self._update_bullets()
                self._update_aliens()
                self.explosions.update()

            self._update_screen()
            self.clock.tick(60)

    def _update_bullets(self):
        """Update bullet positions and remove old bullets."""
        self.bullets.update()

        for bullet in self.bullets.copy():
            if bullet.rect.bottom <= 0:
                self.bullets.remove(bullet)

        self._check_bullet_alien_collisions()

    def _check_bullet_alien_collisions(self):
        """Handle collisions, explosions, scoring, and level progression."""
        collisions = pygame.sprite.groupcollide(
            self.bullets, self.aliens, True, True
        )

        if collisions:
            for aliens in collisions.values():
                self.stats.score += (
                    self.settings.alien_points * len(aliens)
                )

                for alien in aliens:
                    explosion = Explosion(
                        (alien.rect.centerx, alien.rect.bottom)
                    )
                    self.explosions.add(explosion)
                    self.explosion_sound.play()

            self.sb.prep_score()
            self.sb.check_high_score()

        if not self.aliens:
            self.bullets.empty()
            self.settings.increase_speed()

            self.stats.level += 1
            self.sb.prep_level()

            self._create_fleet()

    def _update_aliens(self):
        """Update aliens and check for collisions with the ship."""
        self._check_fleet_edges()
        self.aliens.update()

        if pygame.sprite.spritecollideany(self.ship, self.aliens):
            self._ship_hit()
        else:
            self._check_aliens_bottom()

    def _ship_hit(self):
        """Remove a life and end the game when no lives remain."""
        self.stats.ships_left -= 1
        self.sb.prep_ships()

        self.bullets.empty()
        self.aliens.empty()
        self.explosions.empty()

        if self.stats.ships_left > 0:
            self._create_fleet()
            self.ship.center_ship()
            sleep(0.5)
        else:
            self.game_active = False
            self.ship.moving_right = False
            self.ship.moving_left = False
            pygame.mouse.set_visible(True)

    def _check_aliens_bottom(self):
        """Check whether any aliens reach the bottom of the screen."""
        for alien in self.aliens.sprites():
            if alien.rect.bottom >= self.settings.screen_height:
                self._ship_hit()
                break

    def _check_events(self):
        """Respond to keyboard and mouse events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                self._check_keydown_events(event)
            elif event.type == pygame.KEYUP:
                self._check_keyup_events(event)
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    self._check_play_button(event.pos)

    def _check_play_button(self, mouse_pos):
        """Start a new game when the player clicks Play."""
        button_clicked = self.play_button.rect.collidepoint(mouse_pos)

        if button_clicked and not self.game_active:
            self.settings.initialize_dynamic_settings()
            self.stats.reset_stats()

            self.sb.prep_score()
            self.sb.prep_high_score()
            self.sb.prep_level()
            self.sb.prep_ships()

            self.game_active = True

            self.bullets.empty()
            self.aliens.empty()
            self.explosions.empty()

            self._create_fleet()
            self.ship.center_ship()

            self.ship.moving_right = False
            self.ship.moving_left = False

            pygame.mouse.set_visible(False)

    def _check_keydown_events(self, event):
        """Respond to player keypresses."""
        if event.key == pygame.K_q:
            sys.exit()

        if self.game_active:
            if event.key == pygame.K_RIGHT:
                self.ship.moving_right = True
            elif event.key == pygame.K_LEFT:
                self.ship.moving_left = True
            elif event.key == pygame.K_SPACE:
                self._fire_bullet()

    def _check_keyup_events(self, event):
        """Respond to player key releases."""
        if event.key == pygame.K_RIGHT:
            self.ship.moving_right = False
        elif event.key == pygame.K_LEFT:
            self.ship.moving_left = False

    def _fire_bullet(self):
        """Create a new bullet and play the laser sound."""
        if len(self.bullets) < self.settings.bullets_allowed:
            new_bullet = Bullet(self)
            self.bullets.add(new_bullet)
            self.laser_sound.play()

    def _create_fleet(self):
        """Create a custom V-shaped fleet below the HUD."""
        alien = Alien(self)
        alien_width, alien_height = alien.rect.size

        center_x = self.settings.screen_width // 2
        spacing_x = alien_width * 1.5
        spacing_y = alien_height

        for position in range(-4, 5):
            x = center_x + position * spacing_x
            x -= alien_width // 2
            y = 100 + alien_height + (4 - abs(position)) * spacing_y

            self._create_alien(int(x), int(y))

    def _create_alien(self, x_position, y_position):
        """Create an alien at the specified position."""
        new_alien = Alien(self)
        new_alien.x = x_position
        new_alien.rect.x = x_position
        new_alien.rect.y = y_position
        self.aliens.add(new_alien)

    def _check_fleet_edges(self):
        """Respond when an alien reaches a screen edge."""
        for alien in self.aliens.sprites():
            if alien.check_edges():
                self._change_fleet_direction()
                break

    def _change_fleet_direction(self):
        """Drop the fleet and reverse its movement direction."""
        for alien in self.aliens.sprites():
            alien.rect.y += self.settings.fleet_drop_speed

        self.settings.fleet_direction *= -1

    def _update_screen(self):
        """Draw game assets, HUD, and the Play button."""
        self.screen.blit(self.background, (0, 0))

        for bullet in self.bullets.sprites():
            bullet.draw_bullet()

        self.ship.blitme()
        self.aliens.draw(self.screen)
        self.explosions.draw(self.screen)
        self.sb.show_score()

        if not self.game_active:
            self.play_button.draw_button()

        pygame.display.flip()


if __name__ == '__main__':
    ai = AlienInvasion()
    ai.run_game()
