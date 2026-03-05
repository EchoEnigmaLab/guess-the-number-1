import random
import time

number =random.randint(1,100)

def intro():
    print("may i ask you for your name?")
    global name
    name =input()
    print(name + ",we are going to play a game.i am thinking of a number betwwn 1 and 100")
    if(number%2==0):
     x= 'even'
    else:
       x='odd'
    print("Go ahead.Guess!")

def pick():
    guessesTaken = 0

    while guessesTaken <6:
       time.sleep(.25)
       enter=input("Guess: ")

       try:
          
           guess = int(enter)

           if guess<=100 and guess>=1:
            guessesTaken=guessesTaken+1

            if guessesTaken<6:
                if guess<number :
                    print("the number you have taken is too less")

        
                if guess>number :
                    print("the number you have taken is too ,much")

                    if guess !=number:
                       time.sleep(.5)
                    print("try again!")
                       
                    if guess==number:
                          break
                       
            if guess>100 or guess<1:
              print("silly goose!the number is out of range")
              time.sleep(.25)
              print("please enter a number between 1 and 100")

       except:
         print("i dont hink that"+enter+" is a number.sorry")
    if guess== number:
       guessesTaken = str(guessesTaken)
    print("Good Job, {}you guesses my number in {}guesses".format(name,guessesTaken))
    if guess !=number:
          print("nope.the number i was thinking of was"+ str(number))

playagain= "yes"
while playagain=="yes" or playagain=="y" or playagain=="Yes" :
        intro()
        pick()
        print("do you want to play again?")
        playagain=input()
               
