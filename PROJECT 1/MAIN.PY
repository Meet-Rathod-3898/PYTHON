# 1 = snake
# -1  = water
# 0 = gun
import random
computer = random.choice([1,-1,0])


yourstr = input("Enter your choice (snake, water, gun): ")
yourdist = {"s" : 1, "w":-1, "g":0}
reversedict = {1:"snake", -1:"water", 0:"gun"}
you = yourdist[yourstr]
print(f"you choice{reversedict[you]} Computer chose {reversedict[computer]}")

if(computer == you):
    print("It's a tie!")
else:
    if(computer ==-1 and you ==1):
        print("you wins!")
    elif(computer ==-1 and you ==0):
         print("you wins!")
    elif(computer ==1 and you ==-1):
         print("you wins!")
    elif(computer ==0 and you ==1):
         print("you wins!")
    elif(computer ==0 and you ==-1):
         print("you wins!")
    else:
         print("something went wrong!")
         
              