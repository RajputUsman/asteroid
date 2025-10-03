import pygame
from constants import *
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

pygame.init()


def main():
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    x = SCREEN_WIDTH / 2
    y = SCREEN_HEIGHT / 2
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)
    Shot.containers = (updatable, drawable, shots)


    player = Player(x, y, PLAYER_RADIUS)
    # Asteroid(200, 150, PLAYER_RADIUS)
    asteroid_field = AsteroidField()   
    clock = pygame.time.Clock()


    while True:
        timepassed = clock.tick(60)
        dt = timepassed/1000
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
    
        updatable.update(dt)
    
        for obj in asteroids:
           
            if obj.collided(player) == True:
                print("Game over!")
                return
            
            for shot in shots:
                if obj.collided(shot):
                    obj.split()
                    shot.kill()
                # return
        # player.update(dt)
        screen.fill("black")
        for obj in drawable:
            obj.draw(screen)
        pygame.display.flip()
        


if __name__ == "__main__":
    main()
