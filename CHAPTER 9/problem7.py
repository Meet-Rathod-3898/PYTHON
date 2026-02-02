

with open("log.txt", "r") as f:
    lines = f.readlines()

lineno = 1
for line in lines:
    if("python" in line):
            print(f"yes python is present in line {lineno}")
            lineno += 1
            break
else:
            print("no python is not present")