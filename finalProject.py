import pygame
import random


pygame.init()

screen_width = 1200
screen_height = 720

screen = pygame.display.set_mode((screen_width, screen_height))

start_img = pygame.image.load('play.png')
exit_img = pygame.image.load('exit.png')

#Title and icon
pygame.display.set_caption("Aim Trainer")
icon = pygame.image.load('icon.png')
pygame.display.set_icon(icon)

#target
target = pygame.image.load('focus.png')
target_width = target.get_width()
target_height = target.get_height()


# c reating a crosshair
cs = pygame.image.load('crosshair.png')
cs_width = cs.get_width()
cs_height = cs.get_height()
pygame.mouse.set_visible(False)



score = 0 #initializing the score


# initializing the font
pygame.font.init()
font = pygame.font.Font("upheavtt.ttf", 40)


# timer
time_event = pygame.event.custom_type()
pygame.time.set_timer(time_event, 1000)
time = 10


class Button():  # for creating buttons
    def __init__(self,image, x, y):
        self.image = image
        self.rect = self.image.get_rect()
        self.rect.topleft = (x,y)
        self.clicked = False


    def draw(self):
        action = False


        pos = pygame.mouse.get_pos()

        if self.rect.collidepoint(pos):
            if pygame.mouse.get_pressed()[0] and self.clicked == False:
                self.clicked = True
                action = True
            if pygame.mouse.get_pressed()[0] == False:
                self.clicked = False

        screen.blit(self.image, (self.rect.x, self.rect.y))


        return action




# to create new positions for the target randomly
def random_position():
    new_X = random.randint(50,1150)
    new_Y = random.randint(100,720 - target_height//2)
    return (new_X, new_Y)

def score_calc(a,b):
    global score
    if a in range(XY[0] + target_width//4,XY[0] + (target_width//4)*3 ):
        if b in range(XY[1] + target_height//4,XY[1] + (target_height//4)*3 ):
            score += 20
        else:
            score += 10
    else:
        score += 10

def accuracy(r_clicks, total_clicks):
    try:
        return r_clicks/total_clicks * 100
    except ZeroDivisionError:
        return 0

def high_score(final_score):
    with open('highScore.txt', 'r') as file:
        lines = file.readlines()
        if int(lines[0]) >= final_score:
            return lines[0]

    with open('highScore.txt', 'w') as file:
        file.write(f"{final_score}")
        return final_score




XY = random_position()
clock = pygame.time.Clock()
clicks = 0
r_clicks = 0

running = True
def game_start():
    global time, r_clicks, clicks , XY, running, score

    time = 10
    r_clicks = 0
    clicks = 0
    XY = random_position()
    score = 0

    target_visible = True
    start = True
    while start:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                start = False
                return

            if event.type == pygame.MOUSEBUTTONDOWN and target_visible: #hitting the target
                if pygame.mouse.get_pressed()[0]:
                    current_pos = pygame.mouse.get_pos()
                    if current_pos[0] + cs_width//2 in range(XY[0], XY[0] + target_width) and current_pos[1] + cs_height//2 in range(XY[1], XY[1] + target_height):
                        score_calc(current_pos[0],current_pos[1])
                        clicks += 1
                        r_clicks += 1
                        XY = random_position()

                    else:
                        clicks += 1

            if event.type == time_event:
                time -= 1



        screen.fill((202,228,241))



        # crosshair
        pos = pygame.mouse.get_pos()
        screen.blit(cs, pos)



        # score/high score display and title
        score_text = font.render("Score:", True, (0,255,0), (202,228,241))
        s_text = font.render(f"{score}", True, (0,255,0), (202,228,241))
        title = font.render("Aim Trainer", True, (255,0,0), (202,228,241))
        screen.blit(score_text, (10,title.get_height()//1 +10))
        screen.blit(s_text, (175,title.get_height()//1 +10))
        screen.blit(title, (600-title.get_width()//2,0))



        #timer display
        timer_text = font.render(f"Time left: {time}",True, (255,0,0), (202,228,241))
        screen.blit(timer_text, (1200 - timer_text.get_width()-25,title.get_height()//1 +10))


        screen.blit(target,XY) #target position


        if time <= 0:
            target_visible = False # not gonna hit the target anymore (by mistake)

            screen.fill((202,228,241))

            #display final scores
            game_over_text = font.render("GAME OVER", True, (255,0,0), (202,228,241))
            final_score_text = font.render("Final Score:", True, (0,255,0), (202,228,241))
            fs_text = font.render(f"{score}", True, (0,255,0), (202,228,241))
            accuracy_text = font.render("Accuracy: ", True, (0,255,0), (202,228,241))
            ac_text = font.render(f"{accuracy(r_clicks, clicks):.2f}%", True, (0,255,0), (202,228,241))
            screen.blit(title, (600-title.get_width()//2,0))
            screen.blit(game_over_text, (600 - game_over_text.get_width()//2, 100))
            screen.blit(final_score_text, (600 - final_score_text.get_width()//2 - fs_text.get_width()//2, 150))
            screen.blit(fs_text, (600 + final_score_text.get_width()//2, 150))
            screen.blit(accuracy_text, (600 - accuracy_text.get_width()//2,200))
            screen.blit(ac_text, (600 + accuracy_text.get_width()//2,200))

            # display high score
            highScore = high_score(score)
            high_score_text = font.render("High score: ", True, (0,255,0), (202,228,241))
            hs_text = font.render(f"{highScore}", True, (0,255,0), (202,228,241))
            screen.blit(high_score_text, (600 - high_score_text.get_width()//2, 250))
            screen.blit(hs_text, (600 + high_score_text.get_width()//2, 250))






            exit_action = final_quit_button.draw()
            if exit_action:
                start = False
                running = False


            restart_action = restart_button.draw()
            if restart_action:
                start = False
                game_start()

            # setting cursor again
            cursor = pygame.image.load("cursor.png")
            screen.blit(cursor, pos)




        pygame.display.update()



start_button = Button(start_img,300,300)
exit_button = Button(exit_img, 750,300)
final_quit_text = font.render('QUIT', True, (0,0,0),(250,228,241))
final_quit_button = Button(final_quit_text, 600 - final_quit_text.get_width()//2, 360)
restart_text = font.render('RESTART', True, (0,0,0),(250,228,241))
restart_button = Button(restart_text, 600 - restart_text.get_width()//2, 410)



def main():
    global running
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False


        screen.fill((202,228,241))



        start_text = font.render("START", True, (0,0,0),(202,228,241))
        exit_text = font.render("EXIT", True, (0,0,0),(202,228,241))
        screen.blit(start_text, (300,450))
        screen.blit(exit_text, (750,450))


        title = font.render("Aim Trainer", True, (255,0,0), (202,228,241))
        screen.blit(title, (600-title.get_width()//2,0))

        start_action = start_button.draw() # returns action (T/F) if clicked
        exit_action = exit_button.draw()

        if start_action:

            game_start()

        if exit_action:

            running = False

        cursor = pygame.image.load("cursor.png")
        pos = pygame.mouse.get_pos()
        screen.blit(cursor,pos)




        pygame.display.update()


if __name__ == "__main__":
    main()

pygame.quit()
