marks = int(input("Enter your marks: "))

if(marks<=100 and marks >=90):
    grade = "excellent"
elif(marks<=90 and marks >=80):
        grade = "a"
elif(marks<=80 and marks >=70):
        grade = "b" 
elif(marks<=70 and marks >=60):
        grade = "c"
elif(marks<=60 and marks >=50):
        grade = "d"

print("your grade is :",grade)        