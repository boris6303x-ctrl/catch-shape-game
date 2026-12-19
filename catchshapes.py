import pygame
import random
import sys


pygame.init()

screen = pygame.display.set_mode((400, 400))
pygame.display.set_caption("CatchShapes")

BASKET_POS = [200, 350]
WHITE = "#ffffff"
BROWN = "#946f53"
RED = "#ff0000"
BLACK = "#000000"
score = 0
shapes_on_ground = 0
in_menu = True
game_over = False
speed_increment = 1
monospace = pygame.font.SysFont("Consolas", 20)
monospace_bold = pygame.font.SysFont("Consolas", 24, bold=True)
monospace_small = pygame.font.SysFont("Consolas", 16)
monospace_title = pygame.font.SysFont("Consolas", 32, bold=True)
x1 = random.randint(0, 400)
x2 = random.randint(0, 400)
x3 = random.randint(0, 400)
y1 = 0
y2 = 0
y3 = 0
shape2_appeared = random.choice([True, False])
shape3_appeared = random.choice([True, False]) if shape2_appeared else False
shapetype1 = 0
shapetype2 = 0
shapetype3 = 0
colour1 = "#000000"
colour2 = "#000000"
colour3 = "#000000"

def set_shapes():
    global shape2_appeared, shape3_appeared, shapetype1, shapetype2, shapetype3
    shape2_appeared = random.choice([True, False])
    shape3_appeared = random.choice([True, False]) if shape2_appeared else False
    shapetype1 = random.randint(1, 4)
    shapetype2 = random.randint(1, 4)
    shapetype3 = random.randint(1, 4)


def set_colours():
    global colour1, colour2, colour3
    colour1 = list(str(hex(random.randint(0x000000, 0xffffff))).replace("0x", "#"))
    if len(colour1) < 7:
        colour1.insert(1, "0"*(7-len(colour1)))
    colour1 = ''.join(colour1)

    colour2 = list(str(hex(random.randint(0x000000, 0xffffff))).replace("0x", "#"))
    if len(colour2) < 7:
        colour2.insert(1, "0"*(7-len(colour2)))
    colour2 = ''.join(colour2)

    colour3 = list(str(hex(random.randint(0x000000, 0xffffff))).replace("0x", "#"))
    if len(colour3) < 7:
        colour3.insert(1, "0"*(7-len(colour3)))
    colour3 = ''.join(colour3)


def count_shapes():
    shape_amount = 1
    if shape2_appeared:
        shape_amount += 1
    if shape3_appeared:
        shape_amount += 1
    return shape_amount


def increase_speed():
    global speed_increment
    while True:
        speed_increment += 1
        if 200 % speed_increment == 0:
            break


def decrease_speed():
    global speed_increment
    while True:
        speed_increment -= 1
        if 200 % speed_increment == 0:
            break


def display_game_over():
    screen.blit(monospace_bold.render("GAME OVER", True, RED), (135, 100))
    screen.blit(monospace.render(f"Score: {score}", True, BLACK), (135, 150))
    screen.blit(monospace_small.render("Press SPACE to try again\nPress BACKSPACE to go to main menu\nOr press ESCAPE or close the window to quit", True, BLACK))


def display_menu():
    global score, shapes_on_ground, speed_increment, game_over, x1, y1, x2, y2, x3, y3
    
    game_over = False
    score = 0
    shapes_on_ground = 0
    speed_increment = 1
    reset_coordinates()
    screen.blit(monospace_title.render("Catch\nShape\nGame", True, BLACK), (150, 50))
    screen.blit(monospace_small.render("Press ENTER to play", True, BLACK), (110, 200))


def draw_shape(shapetype, colour, x, y):
    if shapetype == 1:
        pygame.draw.rect(screen, colour, [x, y, 20, 20])
    if shapetype == 2:
        pygame.draw.circle(screen, colour, [x, y], 10)
    if shapetype == 3:
        pygame.draw.rect(screen, colour, [x, y, 20, 10])
    if shapetype == 4:
        pygame.draw.polygon(screen, colour, [(0+x, 20+y), (10+x, 0+y), (20+x, 20+y)])


def reset_coordinates():
    global x1, x2, x3, y1, y2, y3
    x1 = random.randint(0, 400)
    x2 = random.randint(0, 400)
    x3 = random.randint(0, 400)
    y1 = 0
    y2 = 0
    y3 = 0

def fall_shapes(num_shapes):
    global y1, y2, y3, speed_increment
    y1 += speed_increment
    if num_shapes == 2:
        y2 += speed_increment
    if num_shapes == 3:
        y2 += speed_increment
        y3 += speed_increment


def touching_basket(x, y):
    return (y == BASKET_POS[1]) and (BASKET_POS[0]-50 <= x <= BASKET_POS[0]+50)


def increase_score(x, y):
    global score, shapes_on_ground
    if touching_basket(x, y):
        score += 1
    else:
        shapes_on_ground += 1


def detect_game_over():
    global game_over
    if shapes_on_ground >= 5:
        game_over = True


def main():
    global in_menu, game_over, x1, y1, x2, y2, x3, y3, speed_increment, score, shapes_on_ground, shape2_appeared, shape3_appeared, colour1, colour2, colour3, shapetype1, shapetype2, shapetype3

    engine = True
    clock = pygame.time.Clock()

    while engine:
        set_shapes()
        set_colours()

        shape_amount = count_shapes()
        
        while engine:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    engine = False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_LEFT or event.key == pygame.K_q:
                        if not in_menu:
                            BASKET_POS[0] -= 20
                    elif event.key == pygame.K_RIGHT or event.key == pygame.K_e:
                        if not in_menu:
                            BASKET_POS[0] += 20
                    elif (event.key == pygame.K_EQUALS or event.key == pygame.K_PLUS) and speed_increment != 20:
                        if not in_menu:
                            increase_speed()
                    elif (event.key == pygame.K_MINUS or event.key == pygame.K_UNDERSCORE) and speed_increment != 1:
                        if not in_menu:
                            decrease_speed()
                    elif event.key == pygame.K_SPACE and game_over == True:
                        score = 0
                        shapes_on_ground = 0
                        speed_increment = 1
                        game_over = False
                    elif event.key == pygame.K_RETURN and in_menu == True:
                        in_menu = False
                    elif event.key == pygame.K_BACKSPACE and in_menu == False:
                        in_menu = True
                    elif event.key == pygame.K_ESCAPE:
                        engine = False

            
            screen.fill(WHITE)
            # If there is a bug with colours, uncomment this line:
            # print(colour)
            
            if in_menu:
                display_menu()
            elif game_over:
                display_game_over()
            else:
                draw_shape(shapetype1, colour1, x1, y1)
                if shape_amount == 2:
                    draw_shape(shapetype2, colour2, x2, y2)
                if shape_amount == 3:
                    draw_shape(shapetype2, colour2, x2, y2)
                    draw_shape(shapetype3, colour3, x3, y3)

                pygame.draw.rect(screen, BROWN, [BASKET_POS[0], BASKET_POS[1], 100, 50])

                fall_shapes(shape_amount)

                # impossible to build one function: break must be inside the loop
                if y1 >= 400 or touching_basket(x1, y1):
                    increase_score(x1, y1)

                    if shape_amount == 1:
                        reset_coordinates()
                        break
                    else:
                        shape_amount -= 1
                if y2 >= 400 or touching_basket(x2, y2):
                    increase_score(x2, y2)
                    
                    if shape_amount == 1:
                        reset_coordinates()
                        break
                    else:
                        shape_amount -= 1
                if y3 >= 400 or touching_basket(x3, y3):
                        increase_score(x3, y3)
                        
                        if shape_amount == 1:
                            reset_coordinates()
                            break
                        else:
                            shape_amount -= 1
                screen.blit(monospace_small.render(f"Score: {score}\nSpeed: {speed_increment}", True, BLACK))

            # If there is a bug with the variables in your code, uncomment this line:
            # print(game_over, x1, y1, x2, y2, x3, y3, speed_increment, score, shapes_on_ground, shape2_appeared, shape3_appeared, colour1, colour2, colour3, shapetype1, shapetype2, shapetype3)
            
            pygame.display.flip()
            clock.tick(60)
            detect_game_over()

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()