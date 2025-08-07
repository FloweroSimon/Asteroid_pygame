import pygame
import constants

def main():


    print("Starting Asteroids!")
    print(f"Screen width: {constants.SCREEN_WIDTH}")
    print(f"Screen height: {constants.SCREEN_HEIGHT}")

    screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
    
    dt = 0
    fps_clock = pygame.time.Clock()

    while True:
        
        screen.fill((139, 0, 0))
        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            
        dt = fps_clock.tick(60) / 1000

if __name__ == "__main__":
    main()