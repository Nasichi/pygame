from entity import Entity
import color_defs
import pygame

PLAYER_SIZE = 50
PLAYER_COLOR = color_defs.PLAYER_COLOR
PLAYER_SPEED = 2


class Player(Entity):

    def __init__(self, x, y, image_path:str, size=PLAYER_SIZE, color=PLAYER_COLOR, speed=PLAYER_SPEED):
        super().__init__(size, color, x, y, speed, image_path=image_path)
        self.rect.right = x
        self.rect.top = y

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

        # self.move(self._x_dir * self.speed, self._y_dir * self.speed)        
        # self._x_dir = 0
        # self._y_dir = 0