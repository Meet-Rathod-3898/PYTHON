with open("file.txt", "r") as f:
    content = f.read()

with open("new_file.txt", "w") as f:
    f.write(content)