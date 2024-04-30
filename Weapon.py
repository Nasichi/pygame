import pygame

class Weapon(pygame.sprite.Sprite):
    def __init__(self, x, y, length=50, width=10, color=(255, 0, 0), image_path:str=""):
        pygame.sprite.Sprite.__init__(self)
        self.x = x
        self.y = y
        self.length = length
        self.width = width
        self.color = color
        self.active = False
        self.target_x = None
        self.target_y = None
        self.move_speed = 20
        self.image = pygame.image.load(image_path).convert()
        self.rect = self.image.get_rect()

    def update(self):
        if self.active:
            direction_x = self.target_x - self.x
            direction_y = self.target_y - self.y
            distance = (direction_x ** 2 + direction_y ** 2) ** 0.5
            if distance > self.move_speed:
                self.x += self.move_speed * direction_x / distance
                self.y += self.move_speed * direction_y / distance
            else:
                self.x = self.target_x
                self.y = self.target_y
                self.active = False  # Stops moving once target reached
            


    def draw(self, screen):
        if self.active:
            print("drawing")
            pygame.draw.line(screen, self.color, (self.x, self.y), (self.x + self.length, self.y + self.length), self.width)


    def print_attributes(self):
        for key, value in self.__dict__.items():  # type: ignore
            print(key, value)