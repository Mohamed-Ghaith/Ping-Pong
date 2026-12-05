from pygame import *
import random


class Gamesprite:
    def __init__(self, p_image, x, y, speed, w, h):
        self.image = transform.scale(image.load(p_image), (w, h))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.speed = speed

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))


class Player(Gamesprite):
    def control_player2(self):
        presskeys = key.get_pressed()

        if presskeys[K_UP] and self.rect.y > 0:
            self.rect.y -= self.speed

        if presskeys[K_DOWN] and self.rect.y < wh - self.rect.height:
            self.rect.y += self.speed

    def control_player1(self):
        presskeys = key.get_pressed()

        if presskeys[K_w] and self.rect.y > 0:
            self.rect.y -= self.speed

        if presskeys[K_s] and self.rect.y < wh - self.rect.height:
            self.rect.y += self.speed


class Ball(Gamesprite):
    pass


ww = 700
wh = 500
window = display.set_mode((ww, wh))
window.fill((102, 255, 255))
display.set_caption("Ping Pong")

ball = Ball("ball.png", 325, 225, 10, 50, 50)
player1 = Player("paddle.png", 40, 150, 10, 30, 100)
player2 = Player("paddle.png", 630, 150, 10, 30, 100)

score1 = 0
score2 = 0
winning_score = 5

name1 = input("Enter player 1 name: ")
name2 = input("Enter player 2 name: ")

if name1 == "":
    name1 = "Player 1"

if name2 == "":
    name2 = "Player 2"

font.init()
score_font = font.Font(None, 70)
small_font = font.Font(None, 40)


def reset_ball():
    ball.rect.x = 325
    ball.rect.y = 225

    direction_x = random.choice([-1, 1])
    direction_y = random.choice([-1, 1])

    return 5 * direction_x, 5 * direction_y


def reset_game():
    global score1, score2, speed_x, speed_y, finish, paused

    score1 = 0
    score2 = 0
    speed_x, speed_y = reset_ball()
    player1.rect.y = 150
    player2.rect.y = 150
    finish = False
    paused = False


speed_x, speed_y = reset_ball()

game = True
clock = time.Clock()
fps = 60
finish = False
paused = True
winner = ""

reset_game()

while game:
    for e in event.get():
        if e.type == QUIT:
            game = False

        if e.type == KEYDOWN:
            if e.key == K_p:
                paused = not paused

            if e.key == K_r:
                reset_game()

    if finish != True:
        window.fill((102, 255, 255))

        score_text = score_font.render(str(score1) + "  -  " + str(score2), True, (255, 215, 0))
        window.blit(score_text, (280, 20))

        name_text = small_font.render(name1 + "  vs  " + name2, True, (0, 70, 130))
        window.blit(name_text, (220, 90))

        player1.reset()
        player2.reset()
        ball.reset()

        if paused:
            pause_text = score_font.render("PRESS R TO START", True, (255, 215, 0))
            window.blit(pause_text, (130, 210))

        if paused == False:
            player2.control_player2()
            player1.control_player1()

            ball.rect.x += speed_x
            ball.rect.y += speed_y

            if sprite.collide_rect(ball, player1) or sprite.collide_rect(ball, player2):
                speed_x *= -1

                if abs(speed_x) < 11:
                    if speed_x > 0:
                        speed_x += 1
                    else:
                        speed_x -= 1

            if ball.rect.y < 0:
                ball.rect.y = 0
                speed_y *= -1

            if ball.rect.y > wh - ball.rect.height:
                ball.rect.y = wh - ball.rect.height
                speed_y *= -1

            if ball.rect.x < 0:
                score2 += 1
                speed_x, speed_y = reset_ball()

            if ball.rect.x > ww:
                score1 += 1
                speed_x, speed_y = reset_ball()

            if score1 >= winning_score:
                finish = True
                winner = name1

            if score2 >= winning_score:
                finish = True
                winner = name2

    if finish:
        window.fill((102, 255, 255))

        winner_text = score_font.render(winner + " won!", True, (255, 215, 0))
        window.blit(winner_text, (210, 180))

        restart_text = small_font.render("Press R to play again", True, (0, 70, 130))
        window.blit(restart_text, (225, 260))

    display.update()
    clock.tick(fps)
