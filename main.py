import pygame
from constants import *
from player import *
from asteroid import *
from asteroidfield import *

def main():
    pygame.init()

    # setting up screen, time, sprite groups, 
    # containers for sprites,
    # and sprite instances
    screen = pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0 # seconds
    asteroids= pygame.sprite.Group()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    AsteroidField.containers = (updatable)
    Asteroid.containers = (asteroids,updatable, drawable)
    Player.containers = (updatable, drawable)
    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
    asteroid_field = AsteroidField()
    
    #beginning game loop
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        #drawing black empty screen        
        screen.fill(000)

        #drawing all things onto the screen
        for thing in drawable:
            thing.draw(screen)
        updatable.update(dt)

        #checking for asteroid collisions
        for asteroid in asteroids:
            if asteroid.is_colliding(player):
                print("Game over!")
                running = False

        #refreshing screen/setting FPS
        pygame.display.flip()
        dt = clock.tick(60)/1000

if __name__ == "__main__":
    main()
