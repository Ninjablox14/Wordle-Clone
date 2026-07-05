import pygame
import sys
import random
from words import *

pygame.init()

#Constants
WIDTH, HEIGHT = 633, 900
screen = pygame.display.set_mode((WIDTH,HEIGHT))
background = pygame.image.load("assets/background.png")
background_rect = background.get_rect(center = (317.5,260))
icon = pygame.image.load("assets/icon.png")

pygame.display.set_caption("Wordle")
pygame.display.set_icon(icon)

GREEN = "#6aaa64"
YELLOW = "#c9b458"
GREY = "#787c7e"
OUTLINE = "#3a3a3c"
OLD_OUTLINE = "#d3d6da"
FILLED_OUTLINE = "#878a8c"
BLACK = "#121213"

correct_word = random.choice(WORDS)

ALPHABET = ["QWERTYUIOP", "ASDFGHJKL", "ZXCVBNM"]

Guessed_Letter_font = pygame.font.Font("assets/FreeSansBold.otf",50)
Available_Letter_font = pygame.font.Font("assets/FreeSansBold.otf",25)

screen.fill("#121213")
screen.blit(background, background_rect)
pygame.display.update()
cheat_code = "luffy"
WORDS.append(cheat_code)

LETTER_X_SPACING = 84
LETTER_Y_SPACING = 11
LETTER_SIZE = 75

guesses_count = 0

guesses = [[] for _ in range(6)] 
current_guess = []
current_guess_string = ""
current_letter_bg_x = 112

indicators = []
game_result = ""

class Letter:
    def __init__(self,text,bg_position):
        self.bg_colour = BLACK
        self.text_colour = "white"
        self.bg_position = bg_position
        self.bg_x = bg_position[0]
        self.bg_y = bg_position[1]
        self.bg_rect = ( self.bg_x, self.bg_y, LETTER_SIZE, LETTER_SIZE)
        self.text = text
        self.text_position = (self.bg_x+36,self.bg_y +34)
        self.text_surface = Guessed_Letter_font.render(self.text, True, self.text_colour)
        self.text_rect = self.text_surface.get_rect(center=self.text_position)

    def draw(self):
        pygame.draw.rect(screen, self.bg_colour, self.bg_rect)
        if self.bg_colour == "white":
            pygame.draw.rect(screen,FILLED_OUTLINE, self.bg_rect,3)
        self.text_surface = Guessed_Letter_font.render(self.text, True, self.text_colour)
        screen.blit(self.text_surface,self.text_rect)
        pygame.display.update()

    def delete(self):
        pygame.draw.rect(screen,BLACK, self.bg_rect)
        pygame.draw.rect(screen,OUTLINE, self.bg_rect,1)
        pygame.display.update()
    
class indicator:
    def __init__(self,x,y, letter):
        self.x = x
        self.y = y
        self.text = letter
        self.rect = (self.x,self.y,57,75)
        self.bg_colour = OUTLINE

    def draw(self):
        pygame.draw.rect(screen, self.bg_colour, self.rect)
        self.text_surface = Available_Letter_font.render(self.text, True, "white")
        self.text_rect = self.text_surface.get_rect(center=(self.x+27,self.y+30))
        screen.blit(self.text_surface,self.text_rect)
        pygame.display.update()
indicator_x, indicator_y = 20,600
for i in range(3):
    for letter in ALPHABET[i]:
        new_indicator = indicator(indicator_x, indicator_y, letter)
        indicators.append(new_indicator) #What this do
        new_indicator.draw()
        indicator_x +=60
    indicator_y +=100
    indicator_x = 20
    if i ==0:
        indicator_x = 50
    elif i == 1:
        indicator_x = 105

def check_guess(word):
    global current_guess, current_guess_string, current_letter_bg_x, game_result,guesses_count
    guess_decided = False
    for i in range(5):
        lowercase_letter = word[i].text.lower()
        if lowercase_letter in correct_word:
            if lowercase_letter == correct_word[i]:
                word[i].bg_colour = GREEN
                for indicator in indicators: 
                    if indicator.text == lowercase_letter.upper():
                        indicator.bg_colour = GREEN
                        indicator.draw()
                word[i].text_colour = "white"
                if not guess_decided:
                    game_result = "W"
            else:
                word[i].bg_colour = YELLOW
                for indicator in indicators: 
                    if indicator.text == lowercase_letter.upper():
                        indicator.bg_colour = YELLOW
                        indicator.draw()
                word[i].text_colour = "white"
                game_result = ""
                guess_decided = True
        else:
            word[i].bg_colour = GREY
            for indicator in indicators: 
                if indicator.text == lowercase_letter.upper():
                    indicator.bg_colour = GREY
                    indicator.draw()
            word[i].text_colour = "white"
            game_result = ""
            guess_decided = True
        word[i].draw()
        pygame.display.update()

    guesses_count +=1
    current_guess = []
    current_guess_string = ""
    current_letter_bg_x = 112
    
    if guesses_count == 6 and game_result == "":
        game_result = "L"

def cheat():
    print("If you want the correct word, answer the following:")
    while True:
        ans = input("What's the best anime?\n>> ").lower().strip()
        answers = ["hunter x hunter", "attack on titan", "one piece", "naruto"]
        if ans in answers:
            print("The correct word is",correct_word)
            break
        else:
            print("Please try again! Think of the big 3!")
        

def play_again():
    pygame.draw.rect(screen, BLACK, (0, 550, WIDTH, 350))
    play_again_font = pygame.font.Font("assets/FreeSansBold.otf", 40)
    word_was_text = play_again_font.render(f"The word was {correct_word}!", True, "white")
    word_was_rect = word_was_text.get_rect(center=(WIDTH/2, 650))
    play_again_text = play_again_font.render("Press ENTER to Play Again!", True, "white")
    play_again_rect = play_again_text.get_rect(center=(WIDTH/2, 700))
    screen.blit(word_was_text, word_was_rect)
    screen.blit(play_again_text, play_again_rect)
    pygame.display.update()

def reset():
    global guesses_count, guesses, current_guess_string, current_guess, game_result, correct_word
    screen.fill(BLACK)
    screen.blit(background, background_rect)
    guesses_count = 0
    guesses = [[] for _ in range(6)]
    correct_word = random.choice(WORDS)
    current_guess = []
    current_guess_string = ""
    game_result = ""
    pygame.display.update()
    for indicator in indicators:
        indicator.bg_colour = OUTLINE
        indicator.draw()

def create_new_letter():
    global current_guess_string, current_letter_bg_x
    current_guess_string += key_pressed
    new_letter = Letter(key_pressed, (current_letter_bg_x, guesses_count*84 + LETTER_Y_SPACING))
    current_letter_bg_x += LETTER_X_SPACING
    guesses[guesses_count].append(new_letter)
    current_guess.append(new_letter)
    new_letter.draw()



def delete_letter():
    global current_guess_string, current_letter_bg_x
    guesses[guesses_count][-1].delete()
    guesses[guesses_count].pop()
    current_guess_string = current_guess_string[:-1]
    current_guess.pop()
    current_letter_bg_x -= LETTER_X_SPACING


while True:
    if game_result != "":
        play_again()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN:
                if game_result != "":
                    reset()
                else:
                    if len(current_guess_string) == 5 and current_guess_string.lower() in WORDS:
                        check_guess(current_guess)
            elif event.key == pygame.K_BACKSPACE:
                if len(current_guess_string) > 0:
                    delete_letter()
            else:
                key_pressed = event.unicode.upper()
                if key_pressed in "QWERTYUIOPASDFGHJKLZXCVBNM" and key_pressed != "":
                    if len(current_guess_string) <5:
                        create_new_letter()
    if current_guess_string == cheat_code.upper():
        cheat()