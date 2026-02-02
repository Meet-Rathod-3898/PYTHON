mark1 = int(input("Enter first mark: "))
mark2 = int(input("Enter second mark: "))
mark3 = int(input("Enter third mark: "))

total_percentage = (100 * (mark1 + mark2 + mark3)) / 300

if(total_percentage >= 40 and mark1 >= 33 and mark2 >= 33 and mark3 >= 33):
    print("YOU HAVE PASSED THE EXAMINATION",total_percentage)
else:
    print("YOU HAVE FAILED THE EXAMINATION",total_percentage)