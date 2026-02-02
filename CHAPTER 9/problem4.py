word="donkey"
with open("donkey.txt","r") as f:
   conctent= f.read()
contentnew = conctent.replace(word,"######")
with open("donkey.txt","w") as f:
   f.write(contentnew)