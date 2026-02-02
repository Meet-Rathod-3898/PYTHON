import random

def game():
    print("your playing the number guessing game")
    score = random.randint(1, 100)
    print(f"your score is {score}")
    if(score>high_score):
        print(f"congratulations! you have the highest score{high_score}")
        high_score = score
    return score
game()