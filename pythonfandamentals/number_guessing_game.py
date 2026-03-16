def secret_number ():
    number = 8
    guess_no =  int(input("Guess the number : "))
    if guess_no < 8:
        print("Too low")

    elif guess_no > 8:
        print("Too high") 

    else :
        print("Correct")            

secret_number ()