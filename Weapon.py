import pygame
import math
import utils.config as config
import utils.layer_defs as layer_defs


class Weapon(pygame.sprite.Sprite):
    def __init__(self, x, y, length=50, width=10, color=(255, 0, 0), image_path:str=""):
        pygame.sprite.Sprite.__init__(self)

        # Pygame stuff
        self.original_image = pygame.image.load(image_path).convert_alpha()
        self.image = self.original_image.copy()
        self.rect = self.image.get_rect()
        self._layer = layer_defs.WEAPON_LAYER
        self.color = color

        # Animation bullshit
        self.is_animation_active = False
        self.target_x = None
        self.target_y = None

        self.animation_start = True
        self.animation_counter = 0
        self.ANIMATION_FRAMES = 30 # TODO do these values not need to be set with respect to framerate!?

        self.DEFAULT_WEAPON_ANGLE = -20
        self.DEFAULT_WEAPON_X_OFFSET = 25
        self.DEFAULT_WEAPON_Y_OFFSET = 0
        self.image = pygame.transform.rotate(self.original_image, self.DEFAULT_WEAPON_ANGLE)

        self.weapon_direction_x = None
        self.weapon_direction_y = None

        # Stats
        self.weapon_dmg = 10
        self.weapon_speed = 7

        # Weapon management stuff
        self.hit_enemies = set()


    def update(self):
        pass
            
    def update_weapon_position(self, player_x:int, player_y:int):
        if not self.is_animation_active:
            self.rect.centerx = player_x + self.DEFAULT_WEAPON_X_OFFSET
            self.rect.centery = player_y + self.DEFAULT_WEAPON_Y_OFFSET


    def stabbing(self, player_x:int, player_y:int):
        if self.is_animation_active and self.animation_start:
            self.rect.centerx = player_x
            self.rect.centery = player_y
            self.animation_start = False
            self.animation_counter += 1

            direction_x = self.target_x - player_x
            direction_y = self.target_y - player_y

            distance = math.hypot(direction_x, direction_y)
            if distance == 0: 
                distance = 1 # if the player clicks on themself, we get a 0 division x)

            # Normalize the direction
            self.weapon_direction_x, self.weapon_direction_y = direction_x / distance, direction_y / distance            


        elif self.is_animation_active and self.target_x is not None and self.target_y is not None:
            if self.animation_counter < self.ANIMATION_FRAMES:

                # Move towards the target
                self.rect.centerx += self.weapon_speed * self.weapon_direction_x
                self.rect.centery += self.weapon_speed * self.weapon_direction_y
                
                # Calculate the angle and rotate the image
                angle = math.degrees(math.atan2(-self.weapon_direction_y, self.weapon_direction_x))  # Negative because Pygame y-axis is inverted
                angle -= 90
                self.image = pygame.transform.rotate(self.original_image, angle)
                self.rect = self.image.get_rect(center=self.rect.center)
                
                self.animation_counter += 1
                
            else:
                print("animation finish")
                self.rect.centerx = self.target_x
                self.rect.centery = self.target_y
                self.is_animation_active = False  # Stop the weapon once the target is reached
                self.animation_start = True
                self.animation_counter = 0
                self.hit_enemies = set()
                self.image = pygame.transform.rotate(self.original_image, self.DEFAULT_WEAPON_ANGLE)


    def print_attributes(self):
        for key, value in self.__dict__.items():  # type: ignore
            print(key, value)