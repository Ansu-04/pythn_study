from numpy import random as r

user = input("Enter Your Pick (rock, paper, scissor) :")
computer = ["rock" , "paper" , "scissor"]
x = r.choice(["rock" , "paper" , "scissor"])
print(x)
match user:
    case "rock":
        if x == "rock":
            print(f"Computer chose :{x} & You Chose :{user} ,since boh Chose same \n Its a tie")
        if x == "paper":
            print(f"Computer chose :{x} & You Chose :{user} ,since {x} beats {user} \nYou'v Lost")
        if x == "scissor":
            print(f"Computer chose :{x} & You Chose :{user} ,since {user} beats {x} \nYou'v Won")
    case "paper":
        if x == "paper":
            print(f"Computer chose :{x} & You Chose :{user} ,since boh Chose same \n Its a tie")
        if x == "scissor":
            print(f"Computer chose :{x} & You Chose :{user} ,since {x} beats {user} \nYou'v Lost")
        if x == "rock":
            print(f"Computer chose :{x} & You Chose :{user} ,since {user} beats {x} \nYou'v Won")
    case "scissor":
        if x == "scissor":
            print(f"Computer chose :{x} & You Chose :{user} ,since boh Chose same \n Its a tie")
        if x == "rock":
            print(f"Computer chose :{x} & You Chose :{user} ,since {x} beats {user} \nYou'v Lost")
        if x == "paper":
            print(f"Computer chose :{x} & You Chose :{user} ,since {user} beats {x} \nYou'v Won")
