# if-else statement in Python

age = int(input("Please enter your age: "))

if age < 18:
    print("You are not eligible for voting.")
else:
    print("You are eligible for voting.")


# if-elif-else statement in Python

marks = int(input("Please enter your marks: "))

if marks >= 90:
    print("Grade: A")
elif marks >= 80:
    print("Grade: B")
elif marks >= 70:
    print("Grade: C")
elif marks >= 60:
    print("Grade: D")
elif marks >= 50:
    print("Grade: E")        
else:
    print("Grade: F, you need to work harder.")


# LOOPING STATEMENTS IN PYTHON

# for loop

if True:
    print("For loop example:")
    for i in range(5):
        print(i)

# while loop
if True:
    print("While loop example:")
    count = 0
    while count < 5:
        print(count)
        count += 1