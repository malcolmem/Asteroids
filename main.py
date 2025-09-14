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
    shots = pygame.sprite.Group()
    asteroids= pygame.sprite.Group()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    Shot.containers = (shots, updatable,drawable)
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
        
        #updating updatables
        updatable.update(dt)

        # updating player delay timers
        player.shoot_timer -= dt

        #checking for asteroid collisions
        #end game loop if hit
        # remove both shot and asteroid if collide
        for asteroid in asteroids:
            if asteroid.is_colliding(player):
                print("Game over!")
                running = False
            for shot in shots:
                if asteroid.is_colliding(shot):
                    asteroid.split()
                    shot.kill()
                
        
        #refreshing screen/setting FPS
        pygame.display.flip()
        dt = clock.tick(60)/1000

if __name__ == "__main__":
    main()
