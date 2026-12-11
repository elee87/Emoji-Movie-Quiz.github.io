# This file is to store the move questions
# ---------------- LEVEL 1: EASY ----------------
# For the easy questions I chose very emoji clues

EASY_QUESTIONS = [
  {"emojis": "🦁👑🌅", "title": "The Lion King",
   "answers": ["the lion king", "lion king"]},
  {"emojis": "🐀🍲🗼", "title": "Ratatouille",
     "answers": ["ratatouille"]},
  {"emojis": "💎🚢🧊", "title": "Titanic",
     "answers": ["titanic"]},
  {"emojis": "🐠🔍🌊", "title": "Finding Nemo",
     "answers": ["finding nemo", "nemo"]},
  {"emojis": "⛄❄️👸", "title": "Frozen",
     "answers": ["frozen"]},
  {"emojis": "⚡🧙🦉", "title": "Harry Potter",
     "answers": ["harry potter"]},
  {"emojis": "🏠😱🎄", "title": "Home Alone",
     "answers": ["home alone"]},
  {"emojis": "🚗🏁⚡", "title": "Cars",
     "answers": ["cars"]},
  {"emojis": "🧞🪔🐒", "title": "Aladdin",
     "answers": ["aladdin"]},
  {"emojis": "🌊🐓🌺", "title": "Moana",
     "answers": ["moana"]},
  {"emojis": "🎈🏠👴", "title": "Up",
     "answers": ["up"]},
]

# ---------------- LEVEL 2: MEDIUM ----------------
# For the medium questions I made the emojis more about the charcter and story

MEDIUM_QUESTIONS = [
    {"emojis": "🎹💃🌆", "title": "La La Land",
     "answers": ["la la land", "lalaland"]},
    {"emojis": "🏹🔥🍞", "title": "The Hunger Games",
     "answers": ["the hunger games", "hunger games"]},
    {"emojis": "🕷️🏙️🦸", "title": "Spider-Man",
     "answers": ["spider-man", "spiderman", "spider man"]},
    {"emojis": "🏃🍫🦐", "title": "Forest Gump",
     "answers": ["forest gump", "Forest gump"]},
    {"emojis": "🦖🌴🧬", "title": "Jurassic Park",
     "answers": ["jurassic park", "Jurassic park"]},
    {"emojis": "🌪️👠🐕", "title": "The Wizard of Oz",
     "answers": ["the wizard of oz", "wizard of oz"]},
    {"emojis": "⏰🚗⚡", "title": "Back to the Future",
     "answers": ["back to the future"]},
    {"emojis": "🧹💚💗", "title": "Wicked",
     "answers": ["wicked"]},
     {"emojis": "🍌👓💛", "title": "Despicable Me",
     "answers": ["despicable me", "minions"]},
    {"emojis": "🐼🥋🍜", "title": "Kung Fu Panda",
     "answers": ["kung fu panda"]},
    {"emojis": "🌹🕰️👸", "title": "Beauty and the Beast",
     "answers": ["beauty and the beast"]},
]

# ---------------- LEVEL 3: HARD ----------------
# I made the clues more difficult and only people who watched the movie would understand

HARD_QUESTIONS = [
    {"emojis": "🐴🍊🔫", "title": "The Godfather",
     "answers": ["the godfather", "godfather"]},
    {"emojis": "🎸🧛🌙", "title": "Sinners",
     "answers": ["sinners"]},
    {"emojis": "🦢🩰🪞", "title": "Black Swan",
     "answers": ["Black swan", "black swan"]},
    {"emojis": "🥁🩸⏱️", "title": "Whiplash",
     "answers": ["whiplash"]},
    {"emojis": "☕🥄🧠", "title": "Get Out",
     "answers": ["get out"]},
    {"emojis": "🥯🪨👀", "title": "Everything Everywhere All at Once",
     "answers": ["everything everywhere all at once", "Everything everywhere all at once"]},
    {"emojis": "🌀💤🏢", "title": "Inception",
     "answers": ["inception"]},
    {"emojis": "🍜🪜🏠", "title": "Parasite",
     "answers": ["parasite"]},
    {"emojis": "🚿🔪🏨", "title": "Psycho",
     "answers": ["psycho"]},
    {"emojis": "🧼👊🏢", "title": "Fight Club",
     "answers": ["fight club"]},
]

# There's only gonna be 7 questions asked in total, 2 Easy + 3 Medium + 2 Hard
# Also the levels have more movies than 7 but the game can pick anyone of them randomley to just help keep the game more interesting

QUESTIONS_PER_LEVEL = {
    "Easy": 2,
    "Medium": 3,
    "Hard": 2,
}

# I'm grouping the levels together in order from easiest to hardest

LEVELS = [
    ("Easy", EASY_QUESTIONS),
    ("Medium", MEDIUM_QUESTIONS),
    ("Hard", HARD_QUESTIONS),
]









