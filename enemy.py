from entity import Entity
import utils.color_defs as color_defs
import random

ENEMY_SIZE = 50
ENEMY_COLOR = color_defs.ENEMY_COLOR
ENEMY_SPEED = 1

class Enemy(Entity):

    def __init__(self, x, y, image_path:str, size=ENEMY_SIZE, color=ENEMY_COLOR, speed=ENEMY_SPEED):
        super().__init__(size, color, x, y, speed, image_path=image_path)
        self._x_dir = 0
        self._y_dir = 0

        self.rect.right = x
        self.rect.top = y
        
        self.frame_counter = 0
        self.mov_adjust_period = 60 # Adjust movement direction every n-th frame


    # All enemies move randomly?
    def update(self):

        if self.frame_counter % self.mov_adjust_period == 0:
            self._x_dir = random.sample([-1, 1], 1)[0]
            self._y_dir = random.sample([-1, 1], 1)[0]
            self._x_dir *= self.speed
            self._y_dir *= self.speed

        self.rect.right += self._x_dir
        self.rect.top += self._y_dir
