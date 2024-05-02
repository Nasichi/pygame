import pygame

class Entity(pygame.sprite.Sprite):

    def __init__(self, size, color, x, y, speed, image_path:str):
        pygame.sprite.Sprite.__init__(self)
        self.size = size
        self.color = color
        self.x = x
        self.y = y
        self.speed = speed
        self.image = pygame.image.load(image_path).convert_alpha()
        self.rect = self.image.get_rect()

    def move(self, x_dir, y_dir):
        self.x += x_dir
        self.y += y_dir
    