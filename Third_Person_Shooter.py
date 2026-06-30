import turtle
import random
import math
import time
import vlc

screen = turtle.Screen()
turtle.bgcolor("green")
turtle.title("Third person shooter")

media_player = vlc.MediaPlayer()

player = turtle.Turtle()
player.shape("arrow")
player.shapesize(2,2,2)
player.color("red")
player.goto(0,0)
score = 0
baddies = []
shots = []

turtle.penup()
turtle.hideturtle()
turtle.setposition(-50,350)
turtle.write("Score: "+str(score),font=("ariel",30))

key_down = False

def left():
    player.setheading(180)
    player.forward(5)
    key_down = True

def right():
    player.setheading(0)
    player.forward(5)
    key_down = True
    
def up():
    player.setheading(90)
    player.forward(5)
    key_down = True

def down():
    player.setheading(270)
    player.forward(5)
    key_down = True
    
def collided(a,b,da,db):
    return math.sqrt(((a.xcor() + da/2.0)-(b.xcor() + db/2.0))**2 + ((a.ycor() + da/2.0)-(b.ycor() + db/2.0))**2)
        
def Bad_guys():
    global score
    global bad_guys
    num_of_bad_guys = random.randint(3,5)
    for _ in range(num_of_bad_guys):
        bad_guys = turtle.Turtle()
        bad_guys.hideturtle()
        bad_guys.shape("square")
        bad_guys.color("blue")
        bad_guys.shapesize(1,1,1)
        baddies.append(bad_guys)
        bad_guys.penup()
        bad_guys.goto(random.randint(-500,500),random.randint(-500,500))
        bad_guys.showturtle()
        bad_guys.speed(0.01*num_of_bad_guys)
        bad_guys.setheading(bad_guys.towards(player.pos()))
        turtle.update()
        
    while bad_guys.position() != player.position() and (key_down or not key_down):
        for bad_guys in baddies:
            bad_guys.forward(10)
            if bad_guys.xcor() < -350 or bad_guys.xcor() > 350 or bad_guys.ycor() < -350 or bad_guys.ycor() > 350:
                bad_guys.setheading(bad_guys.towards(player))
            if collided(bad_guys,player,0.5,1) < 15:
                game_over()
            for shot in shots:
                shot.speed(10)
                shot.forward(5)
                if collided(shot,bad_guys,0.25,0.5) < 15:
                    crash = vlc.Media("crash.mp3")
                    media_player.set_media(crash)
                    media_player.play()
                    score += 1
                    turtle.clear()
                    turtle.write("Score: "+str(score),font=("ariel",30))
                    bad_guys.hideturtle()
                    bad_guys.goto(random.randint(-500,500),random.randint(-500,500))
                    Bad_guys()
                    shot.hideturtle()
                    shot.clear()
                    
        
def shoot():
    key_down = True
    shot = vlc.Media("pew.mp3")
    media_player.set_media(shot)
    media_player.play()
    shot = turtle.Turtle()
    shot.shape("circle")
    shot.color("black")
    shot.shapesize(0.5,0.5,1)
    shots.append(shot)
    shot.penup()
    shot.hideturtle()
    shot.goto(player.xcor(),player.ycor())
    shot.setheading(player.heading())
    shot.showturtle()
    turtle.update()
    
def game_over():
    player.hideturtle()
    crash = vlc.Media("crash.mp3")
    media_player.set_media(crash)
    media_player.play()
    for bad_guys in baddies:
        bad_guys.forward(3)
    for shot in shots:
        shot.hideturtle()
    turtle.penup()
    turtle.hideturtle()
    turtle.setposition(-350,0)
    turtle.write("Game over! Your final score is: "+str(score),font=("ariel",30))

screen.listen()
player.penup()
screen.onkey(right,'Right')
screen.onkey(left,'Left')
screen.onkey(up,'Up')
screen.onkey(down,'Down')
screen.onkey(shoot,'space')
Bad_guys()

screen.ontimer(left,1)
screen.ontimer(right,1)
screen.ontimer(up,1)
screen.ontimer(down,1)
screen.ontimer(shoot,1)
screen.ontimer(Bad_guys,1)

screen.mainloop()
