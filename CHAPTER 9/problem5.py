words=["donkey","monkey","tiger"]

with open("donkey.txt","r") as f:
   conctent= f.read()

for word in words:
    content = conctent.replace(word,"#"*len(word))


with open("donkey.txt","w") as f:
   f.write(content)