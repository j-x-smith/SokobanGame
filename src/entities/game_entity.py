import pygame

class GameEntity(pygame.sprite.Sprite):
    def __init__(self, image_source: str, x: int, y: int, speed: int = 0):
        super().__init__()
        self.image = pygame.image.load(image_source).convert_alpha()

        self.rect = self.image.get_rect(topleft=(x, y))
        self.speed = speed

    def update(self):
        pass
