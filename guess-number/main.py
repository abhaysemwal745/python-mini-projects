import random

num = random.randint(0,30)

guess=None

while(True):
    try:
        guess=int(input("Guess the Number bw 0 and 30: "))

        if guess==num:
            print("Yay!! You guessed it right")
            break

        elif guess<num:
            if num-guess>10:
                print("Try going up by 8")
            elif num-guess<3:
                print("Hmm...You are close")
            else:
                print("Maybe go up a little")    
                
        elif guess>num:
            if guess-num>10:
                print("You came too far!")
            elif guess-num<3:
                print("Hmm...You are close")
            else:
                print("Maybe a little down..")
                
    except Exception:
        print("Enter Valid Value")