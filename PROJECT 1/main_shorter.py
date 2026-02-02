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

if((computer-you) == -1 or (computer - you) == 2):
    print("you lose!")
else:
    print ("you win!")