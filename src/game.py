import pygame
from config.config import FPS, SCREEN_WIDTH, SCREEN_HEIGHT
from config.colors import BG_COLOR
from src.entities.player import Player


class Game:
    def __init__(self):
        pygame.init()

        self.running = True
        self.framerate = FPS
        self.clock = pygame.time.Clock()
        self.delta_time = 0.1

        pygame.display.set_caption("Sokoban")
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

        self.player = Player(120,120)

        self.all_sprites = pygame.sprite.Group()
        self.all_sprites.add(self.player)


    def tick(self):
        self.delta_time = self.clock.tick(self.framerate) / 1000
        self.delta_time = max(0.001, min(0.1, self.delta_time))

    def main(self):
        while self.running:
            self.tick()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False

            self.screen.fill(BG_COLOR)

            self.all_sprites.draw(self.screen)

            pygame.display.flip()

        pygame.quit()