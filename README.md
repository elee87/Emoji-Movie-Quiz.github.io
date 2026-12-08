## EMOJI MOVIE QUIZ

Created by: Emma Lee
Course: Creative Coding, Prat Institute
Semester: Fall 2026

## About the Project

An interactive guessing game where the turtle draws 3 emojis that represent a movie, and the player types in their guess. The movies get harder as the game goes on, and the faster you guess, the more points one can earn.

## The Game

7 questions across 3 levels: Easy (2) → Medium (3) → Hard (2)
A hint appears after 2 wrong guesses and you get a total score at the end

## Meet the Designer
Emma Lee

## Try it Yourself
Play in Google Colab 
Copy this Code:

%cd /content
!rm -rf emoji_game
!git clone -q https://github.com/elee87/Emoji-Movie-Quiz.github.io emoji_game
%cd /content/emoji_game
!ls
from project import play_game
play_game()

Click the button below to run the game:
[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/drive/1PdP6Aub-UJPbfRBZwAMf6w0ZRulF5I5c#scrollTo=rTvgTOxWunhc)

## Code Explanation

The code is split into four files so each one has one job:
QuestionBank.py stores every movie, grouped into Easy, Medium and Hard lists.
GameFunctions.py holds the drawing tools (frame, emojis, scoreboard) and the answer checker.
SimpleColabTurtle.py is a turtle used in Google Colab (the game switches to it automatically).
project.py runs the game: it picks questions, loops through them, and adds up the score.


## Files
project.py: main game program (run this one)

GameFunctions.py: drawing, hint and answer-checking helpers

QuestionBank.py: all movie questions by difficulty

SimpleColabTurtle.py: draws the game inside Google Colab

Emoji_Movie_Quiz.ipynb: the Colab notebook people click to play

 
