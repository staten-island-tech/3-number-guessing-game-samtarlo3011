import random
def Guess_Game():
    rand=random.randint(1,10)
    guess=int(input("type number here: "))
    while guess != rand:
        if guess>rand:
            print("too high")
        elif guess<rand:
            print("too low")
        guess=int(input("type another number here: "))
    print("YOU WIN!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")
        

Guess_Game()