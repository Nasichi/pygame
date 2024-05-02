import pygame
import math
import utils.config as config

class Weapon(pygame.sprite.Sprite):
    def __init__(self, x, y, length=50, width=10, color=(255, 0, 0), image_path:str=""):
        pygame.sprite.Sprite.__init__(self)
        self.length = length
        self.width = width
        self.color = color
        self.active = False
        self.target_x = None
        self.target_y = None
        self.move_speed = 3
        self.original_image = pygame.image.load(image_path).convert_alpha()
        self.image = self.original_image.copy()
        self.rect = self.image.get_rect()

        self.animation_start = True
        self.animation_counter = 0
        self.ANIMATION_FRAMES = 60 # TODO do these values not need to be set with respect to framerate!?

    def update(self):
        pass
            

    def draw(self, screen):
        if self.active:
            print("drawing")
            pygame.draw.line(screen, self.color, (self.x, self.y), (self.x + self.length, self.y + self.length), self.width)


    def stabbing(self, player_x:int, player_y:int):
        if self.animation_start:
            self.rect.centerx = player_x
            self.rect.centery = player_y
            self.animation_start = False
            self.animation_counter += 1

        if self.active and self.target_x is not None and self.target_y is not None:
            direction_x = self.target_x - player_x
            direction_y = self.target_y - player_y

            distance = math.hypot(direction_x, direction_y)
            if self.animation_counter < self.ANIMATION_FRAMES:
                # Normalize the direction
                direction_x, direction_y = direction_x / distance, direction_y / distance
                # Move towards the target
                self.rect.centerx += self.move_speed * direction_x
                self.rect.centery += self.move_speed * direction_y
                # Calculate the angle and rotate the image
                angle = math.degrees(math.atan2(-direction_y, direction_x))  # Negative because Pygame y-axis is inverted
                angle -= 90
                self.image = pygame.transform.rotate(self.original_image, angle)
                self.rect = self.image.get_rect(center=self.rect.center)
                
                self.animation_counter += 1
            else:
                self.rect.centerx = self.target_x
                self.rect.centery = self.target_y
                self.active = False  # Stop the weapon once the target is reached
                # self.rect.center = (self.x, self.y)  # Update the rect to final position
                print("ani finish")
                self.animation_start = True
                self.animation_counter = 0


    def print_attributes(self):
        for key, value in self.__dict__.items():  # type: ignore
            print(key, value)