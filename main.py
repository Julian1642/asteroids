import constants
import pygame
import sys
from player import Player
from logger import log_state
from asteroidfield import AsteroidField
from asteroid import Asteroid
from logger import log_event
from shot import Shot


def main():
    version = pygame.version.ver
    print(f"Starting Asteroids with pygame version: {version}")
    print(f"Screen width: {constants.SCREEN_WIDTH}")
    print(f"Screen height: {constants.SCREEN_HEIGHT}")

    pygame.init()

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
    reloj = pygame.time.Clock()
    dt = 0
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = updatable
    Shot.containers = (shots, updatable, drawable)
    jugador = Player(constants.SCREEN_WIDTH / 2, constants.SCREEN_HEIGHT / 2)
    campo_asteroid = AsteroidField()

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        for dibujo in drawable:
            dibujo.draw(screen)
        pygame.display.flip()
        dt = reloj.tick(60) / 1000
        updatable.update(dt)
        for asteroide in asteroids:
            if asteroide.collides_with(jugador):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for disparo in shots:
                if asteroide.collides_with(disparo):
                    log_event("asteroid_shot")
                    asteroide.split()
                    disparo.kill()


if __name__ == "__main__":
    main()
