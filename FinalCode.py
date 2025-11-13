#-----import statements-----
import turtle as trtl
import random as rand
import leaderboard as lb

#set up screen 
wn = trtl.Screen()

wn.setup(width=800, height=800)

#creds for background pic
#created by Mataraelfay on September 4, 2012 on deviantart.com
#https://www.deviantart.com/mataraelfay/art/Ejemplo-tileset-bosque-325243606?ssp_iabi=1682620584076 
wn.bgpic("cobble.gif")

#https://www.pinterest.com/pin/844073155155829697/ 
zombie_image = "zombie.gif"
#https://www.pngitem.com/middle/ihimRhi_stick-figure-png-vector-running-stick-man-png/
stickman_image = "Runne.gif"
wn.addshape(zombie_image)
wn.addshape(stickman_image)
zombie = trtl.Turtle(shape = zombie_image)

stickman = trtl.Turtle(shape = stickman_image)


# Create the Coin line turtle
#https://tingbudong.nyc/Credits
coin_image ="coin.gif"
wn.addshape(coin_image)
coin = trtl.Turtle(shape = coin_image)
coin.penup()
coin.goto(-50, 0)
#http://pixelartmaker.com/art/daedf413619e847
blood_image ="blood.gif"
wn.addshape(blood_image)
blood = trtl.Turtle(shape = blood_image)
blood.hideturtle()
blood.penup()



#variables
# Creds to PLTW Apple Avalanche for onkey https://pltw.read.inkling.com/a/b/5310c007377c46e28d745961310f0c2e/p/dda44e51152a457ba01bf83ee9778a7d


stickman.penup()
stickman.goto(-80,60)


#move stickman
def move_up():
    stickman.setheading(90)
    stickman.forward(10)

def move_down():
    stickman.setheading(270)
    stickman.forward(10)

def move_left():
    stickman.setheading(180)
    stickman.forward(10)

def move_right():
    stickman.setheading(0)
    stickman.forward(10)






#the def
#creds to https://stackoverflow.com/questions/43461566/detecting-collision-in-python-turtle-game

def is_collided_with(a, b):
    return abs(a.xcor() - b.xcor()) < 20 and abs(a.ycor() - b.ycor()) < 20


#make zombie follow
# source with edits >>> https://www.edureka.co/community/51415/how-do-i-make-one-turtle-follow-another-turtle-in-python
#https://stackoverflow.com/questions/43461566/detecting-collision-in-python-turtle-game
#Programmming partner also gave help on structuring the def
def follow_runner():
    global timer
    zombie.penup()
    zombie.setheading(zombie.towards(stickman))
    zombie.forward(5)

    if is_collided_with(stickman,coin):   
        update_score()
        new_xpos = rand.randint(-300,300)
        new_ypos = rand.randint(-300,300)
        coin.hideturtle()
        coin.penup()
        coin.goto(new_xpos, new_ypos)
        coin.showturtle()
        #wn.ontimer(follow_runner, 10)
    if is_collided_with(stickman, zombie):
        print('Uh oh! It looks like the zombie ate your brains!')
        stickman.hideturtle()
        blood.goto(0,0)
        blood.showturtle()
        timer = 0
    else:
        wn.ontimer(follow_runner, 10)
 


    
    


#leaderboard intergrate stuff
#PLTW website on leaderboard
#https://pltw.read.inkling.com/a/b/5310c007377c46e28d745961310f0c2e/p/1163339b3f2247ee9987e28b7585b62b


# leaderboard variables
leaderboard_file_name = "theboard.txt"
player_name = input ("Please enter your player name:")


##-----initialize turtle-----
score = 0
score_write = trtl.Turtle()
score_write.hideturtle()
score_write.penup()
score_write.goto(180,180)
fontz = ("Fixedsys", 30, "bold")
counter = trtl.Turtle()
counter.penup()
counter.hideturtle()
counter.goto(-180,180)
timer = 20
counter_intervel = 1000
timer_up = False


#-----game functions--------


def update_score():
    global score
    score_write.clear()
    score += 1
    score_write.write(score, font=fontz)    


def countdown():
    global timer, timer_up
    counter.clear()
    if timer <= 0:
        counter.write("Times Up!", font=fontz)
        stickman.penup()
        stickman.hideturtle()
        timer_up = True
        final_score = score
        manage_leaderboard(final_score)
    else:
        counter.write("Timer: " + str(timer), font=fontz)
        timer -= 1
        counter.getscreen().ontimer(countdown, counter_intervel)

# manages the leaderboard for top 5 scorers
def manage_leaderboard(final_score):

  #global score
  global coin

  # get the names and scores from the leaderboard file
  leader_names_list = lb.get_names(leaderboard_file_name)
  leader_scores_list = lb.get_scores(leaderboard_file_name)

  # show the leaderboard with or without the current player
  if (len(leader_scores_list) < 5 or final_score >= leader_scores_list[4]):
    lb.update_leaderboard(leaderboard_file_name, leader_names_list, leader_scores_list, player_name, score)
    lb.draw_leaderboard(True, leader_names_list, leader_scores_list, coin, final_score)

  else:
    lb.draw_leaderboard(False, leader_names_list, leader_scores_list, coin, final_score)

  
wn.ontimer(countdown, counter_intervel)
#-----events----------------

follow_runner()
wn.listen()

# attach the movement functions to the keys
wn.onkeypress(move_up, "Up")
wn.onkeypress(move_down, "Down")
wn.onkeypress(move_left, "Left")
wn.onkeypress(move_right, "Right")


wn.mainloop()