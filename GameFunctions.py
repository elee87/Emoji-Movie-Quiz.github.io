# This file is for the smaller functions that help draw something and also checks answers.
import time   # this "time" tool lets the program wait a few seconds

def is_colab():
# Return True if the game is running inside Google Colab.
    try:
        import google.colab   # this only exists inside Colab
        return True
    except ImportError:
        return False


# ---------------------------------------------------------------
# SCORING RULES
# ---------------------------------------------------------------
# Points you earn on the 1st, 2nd, 3rd... try.
# The number of items in this list = the number of tries allowed.
POINTS_BY_ATTEMPT = [10, 7, 5, 3, 1]

# ---------------------------------------------------------------
# SET UP
# ---------------------------------------------------------------
# The font used to draw the emojis on a normal computer.
# Change this ONE line to match your computer:
#   Mac:      "Apple Color Emoji"
#   Windows:  "Segoe UI Emoji"
# (In Google Colab this doesn't matter. Colab picks an emoji font for you.)

EMOJI_FONT = "Apple Color Emoji" # Used Chatgpt for the emoji font part

def setup_screen():
  
    if is_colab():
        # Beacuse Colab can't open turtle windows we use the look-alike turtle
        # from SimpleColabTurtle.py. Its actually the same commands
        from SimpleColabTurtle import ColabScreen, ColabPen
        screen = ColabScreen()
        pen = ColabPen(screen)
    else:
        import turtle
        screen = turtle.Screen()
        pen = turtle.Turtle()

    return finish_setup(screen, pen)


def finish_setup(screen, pen):
    screen.setup(width=700, height=500)   # window size in pixels
    screen.title("Emoji Movie Quiz")
    screen.bgcolor("#1e1e2e")    # dark purple-ish background

    pen.hideturtle()
    pen.speed(0)
    pen.penup()
    return screen, pen


# ---------------------------------------------------------------
# DRAWING FUNCTIONS
# ---------------------------------------------------------------

def write_text(pen, text, x, y, size=18, color="white", font="Arial", align="center"):
    pen.goto(x, y)       # move to the spot (pen is up, so no line is drawn)
    pen.color(color)
    pen.write(text, align=align, font=(font, size, "bold"))


def draw_frame(pen):
# Use turtle to draw a yellow rectangle that the emojis sit inside."""
    pen.color("#f9e2af")
    pen.pensize(4)
    pen.goto(-300, 120)
    pen.setheading(0)
    pen.pendown()
    for _ in range(2):    # a rectangle is "wide side + tall side" twice
        pen.forward(600)
        pen.right(90)
        pen.forward(180)
        pen.right(90)
    pen.penup()


def split_emojis(text):
   # THis is to turn a string like "🦁👑🌅" into a list: ["🦁", "👑", "🌅"].
  # Becaue some emojis (like 🕷️) secretly have an invisible extra character attached. This glues those back onto the emoji before them so each emoji stays in one piece.
    pieces = []
    for character in text:
        is_invisible_extra = character in ("\ufe0f", "\u200d")
        if is_invisible_extra and pieces:
            pieces[-1] += character      # attach to the previous emoji
        else:
            pieces.append(character)     # starting a new emoji
    return pieces


def draw_emojis(pen, emojis):
#cDraw each emoji in the frame: left, middle, right.
    x_positions = [-200, 0, 200]
    emoji_list = split_emojis(emojis)
    # zip() pairs each emoji with an x position, one pair at a time
    for emoji, x in zip(emoji_list, x_positions):
        pen.goto(x, -10)
        pen.color("white")
        pen.write(emoji, align="center", font=(EMOJI_FONT, 60, "normal"))


def draw_screen(pen, level_name, number, total, score, emojis, message=""):
# Wipe the screen and redraw everything (title, score, frame, emojis)
    pen.clear()

    write_text(pen, "🎬 Guess the Movie! 🎬", 0, 215, 22, "#f5c2e7", EMOJI_FONT)
    write_text(pen, f"Question {number} of {total}", -300, 175, 16, "#89b4fa", align="left")
    write_text(pen, f"Level: {level_name}", 0, 175, 16, "#cba6f7")
    write_text(pen, f"Score: {score}", 300, 175, 16, "#a6e3a1", align="right")

    draw_frame(pen)
    draw_emojis(pen, emojis)

    if message:   # only write a message if there is one
        write_text(pen, message, 0, -120, 16, "#fab387")

    pen.getscreen().update()


def pause_for_player(screen, title, message, seconds=2.5):
#This is to give the player a moment to read the result before the next question.
    if is_colab():
        time.sleep(seconds)
    else:
        screen.textinput(title, message)


# ---------------------------------------------------------------
# ANSWER CHECKING
# ---------------------------------------------------------------

def is_correct(guess, answers):
   
    # Return True if the guess matches any accepted answer. .strip() removes extra spaces and .lower() ignores capital letters, so " JAWS " counts the same as "jaws".
    return guess.strip().lower() in answers


def make_hint(title):
    #Making a hint like 'Starts with J — 1 word(s)'
    first_letter = title[0].upper()
    word_count = len(title.split())
    return f"Hint: starts with '{first_letter}' ({word_count} word(s))"


def get_final_rank(score, max_score):
# Fun titles based on the points you get
    if score >= max_score * 0.8:
        return "🏆 Movie Master!"
    if score >= max_score * 0.5:
        return "🍿 Film Fan!"
    return "🎞️ Keep watching movies!"




