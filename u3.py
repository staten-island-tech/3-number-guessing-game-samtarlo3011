import random
def Guess_Game():
    rand=random.randint(1,100)
    guess=input("type number here: ")
    Wrong_Guesses=[]
    while int(guess) != rand:
        if int(guess)>rand:
            print("too high")
        elif int(guess)<rand:
            print("too low")
        Wrong_Guesses.append(guess)
        guess=input("type another number here: ")
    print("YOU WIN!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")
    print(Wrong_Guesses)
Guess_Game()