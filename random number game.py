import random
print("hey welcome to this number guessing game guess a number between 1 to 100")
randnumber=random.randint(1, 100)
userinput=int(input("what is your first guess="))
while userinput!=randnumber:
    diff=abs(userinput-randnumber)
    if diff>=30:
        if userinput>randnumber:
            userinput=int(input("you are far go lower, tell your next guess:"))
        else:
            userinput=int(input("you are far go higher, tell your next guess:"))
    elif diff<30 and diff>10:
        if userinput>randnumber:
            userinput=int(input("getting closer to the number go lower, your next guess:"))
        else:
            userinput=int(input("getting closer to the number go higher, your next guess:"))
    else:
        if userinput>randnumber:
            userinput=int(input("VERY ClOSE go lower, your next guess:"))
        else:
            userinput=int(input("VERY CLOSE go higher, your next guess:"))
print("you  won the game the answer was {}".format(randnumber))
    
