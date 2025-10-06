import random

import pygame
from pygame.examples.grid import Player

from code.Const import WIN_WIDTH, WIN_HEIGHT, COLOR_WHITE, COLOR_BLACK
class Game:
    def __init__(self):
        pygame.init()

        self.player = pygame.transform.scale(pygame.image.load('./asset/mola.png'), (50, 55))
        self.fps = 60
        font = pygame.font.SysFont('comicsans', 24)
        self.timer = pygame.time.Clock()
        self.score = 0
        self.high_score = 0
        self.game_over = False

        #VARIABLES
        self.player_x = 145
        self.player_y = 400
        self.platforms = [[120, 500, 65, 10], [30, 295, 65, 10],
                          [225, 405, 65, 10], [180, 46, 65, 10],
                          [100, 190, 65, 10], [130, 110, 65, 10]]
        self.jump = False
        self.y_change = 0
        self.x_change = 0
        self.player_speed = 3

        #WINDOW
        self.window = pygame.display.set_mode((WIN_WIDTH, WIN_HEIGHT))
        pygame.display.set_caption('Mola - Demo (Trabalho)')

        def check_collisions(rect_list, j):
            global player_x
            global player_y
            global y_change
            for i in range(len(rect_list)):
                if rect_list[i].colliderect([self.player_x, self.player_y + 60, 50, 1]) and self.jump == False and self.y_change > 0:
                    j = True
            return j

        def update_player(y_pos):
            global jump
            global y_change
            jump_height = 11
            gravity = 0.5
            if self.jump:
                self.y_change = -jump_height
                self.jump = False
            y_pos += self.y_change
            self.y_change += gravity
            return y_pos

        def update_platforms(platform_list, y_pos, change):
            global score
            if y_pos < 563 and change < 0:
                for i in range(len(platform_list)):
                    platform_list[i][1] -= change
            else:
                pass
            for i in range(len(platform_list)):
                if platform_list[i][1] > 563:
                    platform_list[i] = [random.randint(10, 245), random.randint(-10, -1), 65, 10]
                    self.score += 1
            return platform_list

        running = True
        while running == True:
            self.timer.tick(self.fps)
            self.window.fill(COLOR_WHITE)
            self.window.blit(self.player, (self.player_x, self.player_y))
            self.blocks = []
            self.score_text = font.render('SCORE: ' + str(self.score), True, COLOR_BLACK)
            self.window.blit(self.score_text, (195, 5))

            for i in range(len(self.platforms)):
                block = pygame.draw.rect(self.window, COLOR_BLACK, self.platforms[i])
                self.blocks.append(block)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE and self.game_over:
                        self.game_over = False
                        self.score = 0
                        self.player_x = 145
                        self.player_y = 400
                        self.platforms = [[120, 500, 65, 10], [30, 295, 65, 10],
                                          [225, 405, 65, 10], [180, 46, 65, 10],
                                          [100, 190, 65, 10], [130, 110, 65, 10]]


                    if event.key == pygame.K_LEFT:
                        self.x_change = -self.player_speed
                    if event.key == pygame.K_RIGHT:
                        self.x_change = self.player_speed

                if event.type == pygame.KEYUP:
                    if event.key == pygame.K_LEFT:
                        self.x_change = 0
                    if event.key == pygame.K_RIGHT:
                        self.x_change = 0

            self.jump = check_collisions(self.blocks, self.jump)
            self.player_x += self.x_change

            if self.player_y < WIN_HEIGHT:
                self.player_y = update_player(self.player_y)
            else:
                self.game_over = True
                self.y_change = 0
                self.x_change = 0

            self.platforms = update_platforms(self.platforms, self.player_y, self.y_change)

            if self.player_x < -20:
                self.player_x = -20
            elif self.player_x > 300:
                self.player_x = 300

            if self.score > self.high_score:
                self.high_score = self.score

            pygame.display.flip()

        pygame.quit()
