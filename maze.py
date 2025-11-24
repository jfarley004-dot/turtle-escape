import turtle
import random

turtle.setup(400,500)                # Determine the window size
wn = turtle.Screen()                 # Get a reference to the window
wn.title("Handling keypresses!")     # Change the window title
wn.bgcolor("cadetblue1")             # Set the background color
tess = turtle.Turtle()               # Create our favorite turtle
maze_maker = turtle.Turtle()
wall_length = 25
width = 5

# Build maze
maze_maker.speed(0)

maze_maker.color("plum1")
tess.color("white")


tess.pensize(5)
maze_maker.pensize(10)

maze_maker.penup()
maze_maker.goto(0,-20)
maze_maker.pendown()


for i in range (8):
   maze_maker.left(90)
   maze_maker.forward(wall_length)
   wall_length += 20


for i in range(30):
   maze_maker.left(90)
   rn = random.randint(1,4)
   if rn == 1:
      wall = random.randint(20,wall_length)
      maze_maker.forward(wall)
      maze_maker.penup()
      maze_maker.forward(30)
      maze_maker.pendown()
      maze_maker.forward(wall_length - wall - 30)

   if rn == 2:
      wall2 = random.randint(20,wall_length)
      maze_maker.forward(wall2)
      maze_maker.left(90)
      maze_maker.forward(40)
      maze_maker.right(180)
      maze_maker.forward(40)
      maze_maker.left(90)
      maze_maker.forward(wall_length - wall2)

   if rn == 3:
      maze_maker.forward(wall_length)
   
   if rn == 4:
      wall = random.randint(20,wall_length)
      maze_maker.forward(wall)
      maze_maker.penup()
      maze_maker.forward(30)
      maze_maker.pendown()
      maze_maker.forward(wall_length - wall - 30)


   wall_length += 20


# The next four functions are our "event handlers".
def h1():
   tess.forward(20)

def h2():
   tess.left(45)

def h3():
   tess.right(45)

def h4():
    wn.bye()                        # Close down the turtle window

# These lines "wire up" keypresses to the handlers we've defined.
wn.onkey(h1, "Up")
wn.onkey(h2, "Left")
wn.onkey(h3, "Right")
wn.onkey(h4, "q")

# Now we need to tell the window to start listening for events,
# If any of the keys that we're monitoring is pressed, its
# handler will be called.
wn.listen()
wn.mainloop()