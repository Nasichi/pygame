import pygame
import Weapon
import enemy

class CollisionManager():

    def check_weapon_collision(self, weapon:Weapon.Weapon, enemy_sprite_group:pygame.sprite.Group):
        enemy_collision_list = pygame.sprite.spritecollide(weapon, enemy_sprite_group, dokill=False)

        for enemy in enemy_collision_list:
            if enemy not in weapon.hit_enemies:
                weapon_dmg = weapon.weapon_dmg
                enemy.take_dmg(weapon_dmg, verbose=True)
                weapon.hit_enemies.add(enemy)