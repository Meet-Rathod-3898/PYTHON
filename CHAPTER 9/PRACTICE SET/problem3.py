def generattable(n):
    with open(f"table_of_{n}.txt", "w") as f:
        for i in range(1, 11):
            f.write(f"{n} x {i} = {n*i}\n")

for i in range(2,21):
    generattable(i)