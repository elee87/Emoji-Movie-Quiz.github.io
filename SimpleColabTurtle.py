# Problem: Google Colab runs in a web browser, so Python's normal turtle can't open its own window there.
# Solution: this file is a tiny "pretend turtle". It has the SAME commands as the real turtle (goto, forward, right, write...), but instead of opening a window it builds a picture and shows it inside the notebook.

from IPython.display import display, HTML    # I used chatgpt to help with this command because I did not know how to display a picture in the notebook.
class ColabScreen: #this is like turtle.Screen() and it holds the picture and asks for typed answers
  def __init__(self):
        self.width = 700
        self.height = 500
        self.background = "white"
        self.shapes = [] 
        self.picture = None # this remembers where the picture is in the notebook

  def setup(self, width, height):
        self.width = width
        self.height = height

  def title(self, text):
        pass

  def bgcolor(self, color):
        self.background = color

  def exitonclick(self):
        pass 

  def textinput(self, title, prompt):
        answer = input(title + ": " + prompt + "  > ")
        if answer.strip().lower() == "skip":
            return None
        return answer

  def update(self):
        """Show the picture. The first time we display it; after that we swap it in place."""
        svg = self.make_picture()
        if self.picture is None:
            self.picture = display(HTML(svg), display_id=True)
        else:
            self.picture.update(HTML(svg))

  def make_picture(self):
        start = ('<svg xmlns="http://www.w3.org/2000/svg" width="' + str(self.width * 0.8) +
                 '" height="' + str(self.height * 0.8) +
                 '" viewBox="0 0 ' + str(self.width) + ' ' + str(self.height) + '">')
        background = ('<rect width="' + str(self.width) + '" height="' + str(self.height) +
                      '" fill="' + self.background + '"/>')
        return start + background + "".join(self.shapes) + "</svg>"

class ColabPen:

  def __init__(self, screen):
        self.screen = screen
        self.x = 0               # where the turtle is
        self.y = 0
        self.heading = 0         # 0 means facing right and -90 means facing down
        self.is_down = True      # True = pen is touching the paper
        self.pen_color = "black"
        self.size = 1

  def hideturtle(self):
        pass

  def speed(self, value):
        pass

  def penup(self):
        self.is_down = False

  def pendown(self):
        self.is_down = True

  def color(self, color):
        self.pen_color = color

  def pensize(self, size):
        self.size = size

  def setheading(self, angle):
        self.heading = angle

  def right(self, angle):
        self.heading = self.heading - angle

    # ---- these commands move the turtle
  def goto(self, x, y):
        if self.is_down:
            # So the turtle's (0,0) is the MIDDLE and up is positive
            # And the picture's (0,0) is the TOP-LEFT and down is positive.
            # So we have to shift x by half the width and flip y.
            x1 = self.x + self.screen.width / 2
            y1 = self.screen.height / 2 - self.y
            x2 = x + self.screen.width / 2
            y2 = self.screen.height / 2 - y
            line = ('<line x1="' + str(x1) + '" y1="' + str(y1) +
                    '" x2="' + str(x2) + '" y2="' + str(y2) +
                    '" stroke="' + self.pen_color + '" stroke-width="' + str(self.size) +
                    '" stroke-linecap="round"/>')
            self.screen.shapes.append(line)
        self.x = x
        self.y = y

  def forward(self, distance):
        direction = self.heading % 360
        if direction == 0:
            self.goto(self.x + distance, self.y)
        elif direction == 90:
            self.goto(self.x, self.y + distance)
        elif direction == 180:
            self.goto(self.x - distance, self.y)
        else:
            self.goto(self.x, self.y - distance)

  def write(self, text, align="left", font=("Arial", 8, "normal")):
        name = font[0]
        size = font[1]
        style = font[2]

        # Turtle says "left/center/right", pictures say "start/middle/end"
        if align == "center":
            anchor = "middle"
        elif align == "right":
            anchor = "end"
        else:
            anchor = "start"

        fonts = "'" + name + "', 'Noto Color Emoji', 'Segoe UI Emoji', 'Apple Color Emoji', sans-serif"
        x = self.x + self.screen.width / 2
        y = self.screen.height / 2 - self.y
        words = ('<text x="' + str(x) + '" y="' + str(y) + '" fill="' + self.pen_color +
                 '" text-anchor="' + anchor + '" style="font-family:' + fonts +
                 ';font-size:' + str(size) + 'pt;font-weight:' + style + '">' +
                 str(text) + '</text>')
        self.screen.shapes.append(words)

  def clear(self):
        self.screen.shapes.clear()

  def getscreen(self):
        return self.screen






