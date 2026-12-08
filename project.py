import random

from QuestionBank import LEVELS, QUESTIONS_PER_LEVEL

from GameFunctions import POINTS_BY_ATTEMPT   # the points for the 1st, 2nd, 3rd try
from GameFunctions import EMOJI_FONT          # the font used to draw emojis 
from GameFUnctions import is_colab
from GameFunctions import setup_screen        # makes the game screen
from GameFunctions import write_text          # writes words on the screen
from GameFunctions import draw_screen         # draws the whole question screen
from GameFunctions import is_correct          # checks if a guess is right
from GameFunctions import make_hint           # makes a hint like "starts with J"
from GameFunctions import get_final_rank      # gives a rank like "Movie Master!"
from GameFunctions import pause_for_player    # waits a moment so the viewer can read


# ---------------------------------------------------------------
# PICK THE QUESTIONS
# ---------------------------------------------------------------

def build_question_list():
   
    all_questions = []   # an empty list. We will fill it up.

    # Going through each level: Easy, then Medium, then Hard
    for level in LEVELS:
        level_name = level[0]
        level_questions = level[1]

        # How many questions should we ask from this level?
        how_many = QUESTIONS_PER_LEVEL[level_name]

        # If a level has fewer movies than we want, just use all of them
        if how_many > len(level_questions):
            how_many = len(level_questions)

        chosen = random.sample(level_questions, how_many)

        for question in chosen:
            all_questions.append([level_name, question])

    return all_questions   # Easy ones come first, so the game gets harder!


# ---------------------------------------------------------------
# ASKING A QUESION
# ---------------------------------------------------------------
def play_question(screen, pen, level_name, number, total, question, score):
    #Ask ONE question. Gives back the points the player won (0 if they fail).The player gets several tries, and the points get smaller each time.
    max_tries = len(POINTS_BY_ATTEMPT)   # how many tries are allowed
    message = ""

    # This loop repeats once for each try.
    # "attempt" counts 0, 1, 2, 3... so attempt 0 is the FIRST try.
    for attempt in range(max_tries):

        points_available = POINTS_BY_ATTEMPT[attempt]

        # After 2 wrong guesses it shows a hint
        if attempt >= 2:
            message = make_hint(question["title"])

        # Draw the emojis on the screen
        draw_screen(pen, level_name, number, total, score, question["emojis"], message)

        # Ask the player for their guess.
        # (The f before the quotes lets us put {variables} inside the text.)
        guess = screen.textinput("Question " + str(number),
                                 f"What movie is this?  (worth {points_available} points)")

        # This is for if the player cancelled or typed "skip", the guess is "None".
        if guess is None:
            break
        # for when they get the question correct
        if is_correct(guess, question["answers"]):
            draw_screen(pen, level_name, number, total, score + points_available,
                        question["emojis"], f"✅ Correct! +{points_available} points")
            pause_for_player(screen, "Nice!",
                             f"Correct! You earned {points_available} points.\nPress OK to continue.", 2)
            return points_available
        # when they get the question wromg
        tries_left = max_tries - attempt - 1
        if tries_left > 0:
            message = f"❌ Not quite! {tries_left} tries left."

    # If the player ran out of tries (or skipped).Shows the real answer so they can learn it.
    
    draw_screen(pen, level_name, number, total, score, question["emojis"],
                f"The answer was: {question['title']}")
    pause_for_player(screen, "Out of tries",
                     f"The answer was: {question['title']}\nPress OK to continue.", 3)
    return 0


# --------------------------------------------------------------
#n SHOW THE FINAL SCORE


def show_final_score(pen, score, total_questions):

    # The best possible score = every question right on the first try
    max_score = total_questions * POINTS_BY_ATTEMPT[0]

    pen.clear()
    write_text(pen, "Game Over!", 0, 120, 36, "#f9e2af")
    write_text(pen, f"Final Score: {score} / {max_score}", 0, 40, 28, "#a6e3a1")
    write_text(pen, get_final_rank(score, max_score), 0, -30, 24, "#f5c2e7", EMOJI_FONT)
    write_text(pen, "Thanks for playing!", 0, -140, 14, "white")
def is_colab():
    try:
        import google.colab
        return True
    except ImportError:
        return False
    pen.getscreen().update()

#----------------------------------------------------------------
#PLAY WHOLE GAME

def play_game():

    screen, pen = setup_screen()
    questions = build_question_list()
    total = len(questions)
    score = 0
    number = 0

    for item in questions:
        level_name = item[0]
        question = item[1]
        number = number + 1

        points = play_question(screen, pen, level_name, number, total, question, score)

        score = score + points   # add those points to the total score

    show_final_score(pen, score, total)
    screen.exitonclick()

# ---------------------------------------------------------------
# STEP 6: START THE GAME
# ---------------------------------------------------------------
# This line means: "start the game only when this file is RUN directly".
# (When the Colab notebook does "from project import play_game", it
#  skips this line, and the notebook starts the game itself.)
if __name__ == "__main__":
    play_game()
