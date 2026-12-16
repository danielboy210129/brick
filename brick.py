import pygame
import random
import pygame_menu

def main():
    class Menu(pygame_menu.Menu):
        def __init__(self, root):
            super().__init__(
                pygame.display.get_caption()[0],
                root.get_size()[0],
                root.get_size()[1]
            )
            self.root = root

        def flip(self, events):
            if self.is_enabled():
                self.update(events)

            if self.is_enabled():
                self.draw(self.root)

    def createBricksList():
        global bricks_list
        bricks_list = []

        brick_width = 60
        brick_height = 25
        gap = 10

        screen_width = screen.get_width()

        total_width = 10 * brick_width + 9 * gap
        start_x = (screen_width - total_width) // 2
        start_y = 40

        for row in range(5):
            for col in range(10):
                x = start_x + col * (brick_width + gap)
                y = start_y + row * (brick_height + gap)
                bricks_list.append(
                    (x, y, x + brick_width, y + brick_height)
                )

        return bricks_list

    class Brick():
        def __init__(self, color, width, height):
            self.color = color
            self.width = width
            self.height = height

        def drawBricks(self, width, height, color, bl):
            self.width = 60
            self.height = 25

            for coords in bl:
                ball_left = x - 10
                ball_right = x + 10
                ball_top = y - 10
                ball_bottom = y + 10

                b_left = coords[0]
                b_top = coords[1]
                b_right = coords[2]
                b_bottom = coords[3]

                if (
                    ball_right > b_left
                    and ball_left < b_right
                    and ball_bottom > b_top
                    and ball_top < b_bottom
                ):
                    bl.remove(coords)
                    print(len(bl))
                    stuff = [False, len(bl)]
                    return stuff

            for b in bl:
                # rect is function, not draw
                pygame.draw.rect(
                    screen,
                    self.color,
                    (b[0], b[1], self.width, self.height)
                )

            score = (50 - len(bl)) * 10
            create_label(
                f"Score: {str(score)}",
                30,
                (255, 255, 255),
                10,
                10
            )

    class Ball():
        def __init__(self, screen, color, radius, speed):
            self.screen = screen
            self.color = color
            self.radius = radius
            self.speed = speed
            self.x = screen.get_width() // 2
            self.y = screen.get_height() - 100

        def move(self, ball_x, ball_y):
            pygame.draw.circle(
                self.screen,
                self.color,
                (ball_x, ball_y),
                self.radius
            )

    class Platform():
        def __init__(self, screen, color, width, height, speed):
            self.screen = screen
            self.color = color
            self.width = width
            self.height = height
            self.speed = speed
            self.x = (screen.get_width() - width) // 2

        def create_platform(self):
            pygame.draw.rect(
                self.screen,
                self.color,
                (
                    self.x,
                    self.screen.get_height() - 50,
                    self.width,
                    self.height
                )
            )

    pygame.init()

    screen = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("Brick Game")

    clock = pygame.time.Clock()

    ball = Ball(screen, (0, 0, 255), 10, 5)
    brick = Brick((255, 0, 0), 60, 25)
    platform = Platform(screen, (0, 255, 0), 100, 15, 10)

    x_speed = 0

    running = True
    x = 400
    y = 500
    k = random.choice([-2, -1, 1, 2])

    ball_y_speed = ball.speed

    def create_label(text, font_size, color, x, y):
        font = pygame.font.SysFont(None, font_size)
        label = font.render(text, True, color)
        screen.blit(label, (x, y))

    def varry_x_speed():
        return random.randint(-2, 2)

    def bounce_edge():
        if y < 0:
            return 1
        elif x > screen.get_width():
            return 2
        elif x < 0:
            return 3
        elif y > screen.get_height():
            return 4

    bricklist = createBricksList()

    def checkPlatformBallCollission():
        ball_left = x - 10
        ball_right = x + 10
        ball_top = y - 10
        ball_bottom = y + 10

        platform_left = platform.x
        platform_right = platform.x + platform.width
        platform_top = screen.get_height() - 50
        platform_bottom = platform_top + platform.height

        if (
            ball_right > platform_left
            and ball_left < platform_right
            and ball_bottom > platform_top
            and ball_top < platform_bottom
        ):
            return True

        return False

    state = "menu"

    def disable_menu():
        nonlocal state
        menu1.disable()
        state = "playing"

    menu1 = Menu(screen)
    menu1.add.button("Start Game", disable_menu)

    def set_color(color):
        ball.color = color

    def set_ball_speed(v_y):
        nonlocal ball_y_speed
        try:
            ball_y_speed = int(v_y)
            ball.speed = int(v_y)
        except:
            pass

    menu1.add.color_input(
        "Pick your color",
        "rgb",
        onchange=set_color
    )

    menu1.add.text_input(
        "Enter your ball speed: ",
        onchange=set_ball_speed
    )

    while running:
        events = pygame.event.get()

        for event in events:
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_a:
                    x_speed = -5

                if event.key == pygame.K_d:
                    x_speed = 5

            if event.type == pygame.KEYUP:
                if event.key == pygame.K_a or event.key == pygame.K_d:
                    x_speed = 0

        screen.fill((0, 0, 0))

        if state == "playing":
            val = brick.drawBricks(
                60,
                25,
                (255, 0, 0),
                bricklist
            )

            if val:
                ball_y_speed *= -1

            platform.x += x_speed

            if platform.x < 0:
                platform.x = 0

            if platform.x + platform.width > screen.get_width():
                platform.x = screen.get_width() - platform.width

            edge = bounce_edge()

            if edge == 1:
                ball_y_speed = abs(ball_y_speed)

            elif edge == 2:
                k = -abs(k)

            elif edge == 3:
                k = abs(k)

            elif edge == 4:
                print("Game lost")
                pygame.quit()
                return

            if checkPlatformBallCollission():
                ball_y_speed = -abs(ball_y_speed)
                k = varry_x_speed()

            x += k
            y += ball_y_speed

            ball.move(x, y)
            platform.create_platform()

            if val:
                if val[1] == 0:
                    main()
                    return

        menu1.flip(events)

        pygame.display.flip()
        clock.tick(65)

    pygame.quit()

main()