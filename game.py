import pygame
import random
from sys import exit

pygame.init()

# images 
background_image = 'images/background.jpg'
player_character_image = 'images/player.png'
enemy_character_image = 'images/enemy.png'
bullet = 'images/bullet.png'

# Screen info
screen_width = 800
screen_height = 600
screen = pygame.display.set_mode((screen_width, screen_height))
background = pygame.image.load(background_image).convert()
pygame.display.set_caption("Game Project")

# Initial game states
start_screen_display = True
running = False
over_screen_display = False

# Bullet info
bullet_image_rep = pygame.image.load(bullet)
bullets_magazine = []

# Player info
player_image = pygame.image.load(player_character_image)
player_X = 100
player_Y = 300
player_X_change = 0
player_Y_change = 0
player_instance = []

# Enemy info
enemy_image = pygame.image.load(enemy_character_image)
enemy_list = []


# Score
destroy_value = 0

# Hitbox Debug - use if hitboxes need to be shown
hitbox_debug = False


# Classes
class Bullet:

    bullet_speed = 0.8

    def __init__(self, x, y):
        self.bullet_position_X = x
        self.bullet_position_Y = y
        self.bullet_hitbox = 0

        # pygame.draw.rect(self.surface, self.color, pygame.Rect(self.position_X, self.position_Y, 15, 15), 0)

    def fire(self):
        self.bullet_position_X += self.bullet_speed

        self.bullet_hitbox = pygame.Rect(self.bullet_position_X + 32, self.bullet_position_Y + 16, 32, 32)

        screen.blit(bullet_image_rep, (self.bullet_position_X + 32, self.bullet_position_Y + 16))

        if hitbox_debug:
            pygame.draw.rect(screen, (0, 0, 0), self.bullet_hitbox, 2)


class Enemy:
    def __init__(self):
        self.enemy_position_X = 900
        self.enemy_position_Y = random.randint(50, 520)
        self.enemy_speed = 0.4
        self.enemy_hitbox = 0

    def move(self):
        self.enemy_position_X -= self.enemy_speed
        screen.blit(enemy_image, (self.enemy_position_X, self.enemy_position_Y))
        self.enemy_hitbox = pygame.Rect(self.enemy_position_X, self.enemy_position_Y, 64, 64)
        if hitbox_debug:
            pygame.draw.rect(screen, (0, 0, 0), self.enemy_hitbox, 2)


class Player:

    def __init__(self, x, y):
        self.player_X = x
        self.player_Y = y
        self.player_hitbox = 0

    def move(self):
        self.player_hitbox = pygame.Rect(player_X, player_Y, 64, 64)
        if hitbox_debug:
            pygame.draw.rect(screen, (0, 0, 0), self.player_hitbox, 2)
        screen.blit(player_image, (self.player_X, self.player_Y))



# User defined functions
def start_screen():
    screen.blit(background, (0, 0))

    # Title
    title_font = pygame.font.Font('freesansbold.ttf', 50)
    display = title_font.render("SpongeBob Space Shooter", True, (255, 255, 255))
    screen.blit(display, (75, 200))

    # Instructions
    instruction_font = pygame.font.Font('freesansbold.ttf', 25)
    instruction1 = instruction_font.render("press SPACE to play", True, (255, 255, 255))
    instruction2 = instruction_font.render("Space - Shoot", True, (255, 0, 0))
    instruction3 = instruction_font.render("Move - Arrow Keys", True, (0, 0, 255))

    screen.blit(instruction1, (275 ,300))
    screen.blit(instruction2, (275 ,340))
    screen.blit(instruction3, (275 ,380))


def show_value(x,y, value_type, value_number):
    score = font.render( value_type + str(value_number), True, (255, 255, 255))
    screen.blit(score, (x, y))


def game_over(x, y, enemies_destroyed):
    display = font_game_over.render("Game Over", True, (255, 255, 255))
    screen.blit(display, (x, y))
    calculated_score = enemies_destroyed 
    score_board = total_score.render("Score: {:.0f}".format(calculated_score), True, (255, 255, 255))
    screen.blit(score_board, (x, y + 50))

def reset_game():
    global player_X, player_Y, player_X_change, player_Y_change
    global bullets_magazine, bullet_capacity
    global enemy_list, destroy_value, round_counter, enemy_speed_up

    # Reset Player position
    player_X = 100
    player_Y = 300
    player_X_change = 0
    player_Y_change = 0

    # Clear lists 
    bullets_magazine.clear()
    enemy_list.clear()

    # Reset scores and original values
    bullet_capacity = 10
    destroy_value = 0
    round_counter = 1
    enemy_speed_up = 0.4
    


# Start Screen Loop
while start_screen_display:
    start_screen()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                start_screen_display = False
                running = True
                break
            elif event.key == pygame.K_ESCAPE:
                pygame.quit()
                exit()
        else:
            pass
    pygame.display.update()

# Variables
round_counter = 1
round_up = True
enemy_speed_up = 0.4 # Enemies base speed
bullet_capacity = 10 # Initialize number of bullets you can use

# Main Game Loop
while running:

    # Enemy spawner
    enemy_spawn = random.randint(1, 500)

    if enemy_spawn == 10:
        enemy_list.append(Enemy())

    # Font of score-box and gameover display
    font = pygame.font.Font('freesansbold.ttf', 32)
    font_game_over = pygame.font.Font('freesansbold.ttf', 50)
    total_score = pygame.font.Font('freesansbold.ttf', 25)

    # Make background
    screen.blit(background, (0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

        # Player movement and Exit
        if event.type == pygame.KEYDOWN:  # When key is pressed

            if event.key == pygame.K_ESCAPE:
                pygame.quit()
                exit()

            elif event.key == pygame.K_LEFT:
                player_X_change = -0.7

            elif event.key == pygame.K_RIGHT:
                player_X_change = 0.7

            elif event.key == pygame.K_UP:
                player_Y_change = -0.7

            elif event.key == pygame.K_DOWN:
                player_Y_change = 0.7

            elif event.key == pygame.K_SPACE:
                if bullet_capacity > 0:
                    bullets_magazine.append(Bullet(player_X, player_Y))   # Fire bullets
                    bullet_capacity -= 1

        if event.type == pygame.KEYUP:  # When key is released

            if event.key == pygame.K_LEFT:
                player_X_change = 0

            elif event.key == pygame.K_RIGHT:
                player_X_change = 0

            elif event.key == pygame.K_UP:
                player_Y_change = 0

            elif event.key == pygame.K_DOWN:
                player_Y_change = 0

    # Player change of position
    player_X += player_X_change
    player_Y += player_Y_change

    # Display player + hitbox
    player = Player(player_X, player_Y)
    player.move()

    # Bullet/enemy collision
    for enemy in enemy_list:
        enemy.move()
        enemy.enemy_speed = enemy_speed_up   # Update enemy speed based on round number
        if enemy.enemy_position_X < -64:
            enemy_list.remove(enemy)
        if enemy.enemy_position_X < 0:
            pass
        if pygame.Rect.colliderect(player.player_hitbox, enemy.enemy_hitbox):
            running = False
            over_screen_display = True
            break

    for bullet in bullets_magazine:
        bullet.fire()
        for i in enemy_list:
            if pygame.Rect.colliderect(bullet.bullet_hitbox, i.enemy_hitbox):
                bullets_magazine.remove(bullet)
                enemy_list.remove(i)
                destroy_value += 1
        if bullet.bullet_position_X > 800:
            bullets_magazine.remove(bullet)

    # Boundaries
    if player_X <= 0:
        player_X = 0
        if player_Y >= 536:
            player_Y = 536
        elif player_Y <= 0:
            player_Y = 0

    elif player_X >= 736:
        player_X = 736
        if player_Y <= 0:
            player_Y = 0
        elif player_Y >= 536:
            player_Y = 536

    elif player_Y <= 0:
        player_Y = 0

    elif player_Y >= 536:
        player_Y = 536

    # Displayed the number of enemies destroyed
    show_value(550, 25, 'Destroyed : ', destroy_value)

    # Display bullet capacity
    screen.blit(bullet_image_rep, (40, 24))
    pygame.display.update
    show_value(80, 25, " x ", bullet_capacity )

    # Rounds 
    if destroy_value % 5 == 0 and destroy_value != 0: # Can be changed to change procession of round number
        if round_up == True:
            round_counter += 1
            bullet_capacity += 10
            enemy_speed_up += 0.1  # Speed up factor of enemies as round number increases
            round_up = False
    else:
        round_up = True

    # Display Round #
    show_value(310, 25, 'Round : ' , round_counter)
    

    # Gameover screen
    while over_screen_display:

        # Restart prompt
        title_font = pygame.font.Font('freesansbold.ttf', 50)
        display = title_font.render("press SPACE to restart", True, (255, 255, 255))
        display_esc = title_font.render("press ESCAPE to exit", True, (255, 255, 255))
       

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    exit()

            # Restart 
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    reset_game()            
                    over_screen_display = False 
                    running = True          

        screen.blit(background, (0, 0))
        screen.blit(display, (150, 100)) # Restart prompt
        screen.blit(display_esc,(150, 400)) # Exit prompt
        game_over(260, 260, destroy_value)
        
        pygame.display.update()

    pygame.display.update()





