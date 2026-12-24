# Asteroids

## Tools/Stack
- Python 3.13
- uv Project/Package Manager
- Pygame 2.6.1 

## What is uv?
- It is a python project and package manager written in Rust (so it pretty fast)
- It manages project dependencies and environments 
- Used to select python version and install particular version of pygame
- Some basic commands:

```
uv init --no-package --python 3.13 <your-project-name>

uv venv

uv add pygame==2.6.1
```

## Mutli-file Python Project (Modules)
- Every python file is a module file
- Hence group related variables, functions, and classes together to keep the project organised
- Import code from other modules using:

```
from module_name import my_function
# or import everything: from module_name import *
```

## Constant Module
- Used to store the values for screen size, player speed, etc
- A bunch of random numbers

## Logging
- Used to ensure the game loop logic is correct

## Game Loop
- Every game loop performs 3 essential steps:
    1. Check for user input
    2. Update the game world
    3. Redraw the game world
- Standard pygame setup:

```
import pygmae

def main():

    pygame.init()

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            screen.fill(black)
            pygame.display.flip()

if __name__ == "__main__":
    main()

```

## FPS 
- For simple games modern CPUs can process the entire game loop thousands of times per second
- Hence we effectively limit the number of times the game loop executes, ie the number of frames that generated per second
- The most common way of implementing this is by using the Delta Method
- Here "delta time" represents the amount of time since the frame was drawn to the screen 
- Sample:

```
def main():

    pygame.init()

    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0.0


    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        pygame.display.flip()
        dt = clock.tick(60)/1000


if __name__ == "__main__":
    main()
```
