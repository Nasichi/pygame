from entity import Entity
import utils.color_defs as color_defs
import utils.layer_defs as layer_defs
import pygame
from Weapon import Weapon

PLAYER_SIZE = 50
PLAYER_COLOR = color_defs.PLAYER_COLOR
PLAYER_SPEED = 2


class Player(Entity):

    def __init__(self, x, y, image_path:str, size=PLAYER_SIZE, color=PLAYER_COLOR, speed=PLAYER_SPEED, weapon:Weapon=None):
        super().__init__(size, color, x, y, speed, image_path=image_path)
        self.rect.right = x
        self.rect.top = y
        self.weapon = weapon

        self._layer = layer_defs.PLAYER_LAYER


    def update(self):
        # Key press detection
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            self.rect.right -= self.speed
        if keys[pygame.K_d]:
           self.rect.right += self.speed
        if keys[pygame.K_w]:
            self.rect.top -= self.speed
        if keys[pygame.K_s]:
           self.rect.top += self.speed

        if self.weapon:
            self.weapon.stabbing(self.rect.centerx, self.rect.centery)
            self.weapon.update_weapon_position(self.rect.centerx, self.rect.centery)

    def add_weapon(self, weapon:Weapon):
        self.weapon = weapon