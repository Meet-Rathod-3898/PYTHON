a = int(input("enter a number :"))
table = [a*i for i in range (1,11)]
with open("tables.txt", "a") as f:
    f.write(f"table of n : {a}: {str(table)}  \n")