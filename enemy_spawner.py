from enemy import Enemy
import random
import pygame
import utils.path_defs as path_defs

class EnemySpawner():

    def __init__(self, screen_width, screen_height):
        self.screen_width = screen_width
        self.screen_height = screen_height

        self.enemy_list = [] # TODO can maybe be replaced with a single counter?
        self.enemy_group = pygame.sprite.Group()
        self.MAX_ENEMIES_ON_SCREEN = 5


    def spawn_enemy(self):
        x = random.randrange(0, self.screen_width)
        y = random.randrange(0, self.screen_height)
        enemy = Enemy(x, y, path_defs.ENEMY_ASSET_PATH)
        return enemy
        

    def update_enemies(self, frame_counter:int):
        for enemy in self.enemy_group:
            enemy.frame_counter = frame_counter

    def random_spawner(self, spawn_chance:float):
        """Spawns a random enemy with a given chance between 0 and 1

        Args:
            spawn_chance (float):
        """
        if len(self.enemy_list) < self.MAX_ENEMIES_ON_SCREEN:
            if random.random() < spawn_chance:
                enemy = self.spawn_enemy()
                self.enemy_list.append(enemy)   
                self.enemy_group.add(enemy)
                return enemy