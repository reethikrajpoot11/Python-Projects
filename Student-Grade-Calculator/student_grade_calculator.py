a = float(input("Type your marks in English: "))
b = float(input("Type your marks in Maths: "))
c = float(input("Type your marks in Science: "))
d = float(input("Type your marks in Social Studies: "))
e = float(input("Type your marks in Hindi: "))

marks = [a, b, c, d, e]
valid = True
for mark in marks:
    if 0 <= mark <= 100:
        continue
    else:
        valid = False
        print("Invalid Value check each subject's marks again")
        break
    
if valid:
    total_marks = a+b+c+d+e
    percent = (total_marks/500)*100
    print(f"Your Total Marks are {total_marks} and Percentage is {round(percent, 2)}%")

    if percent >= 90:
        print("Your Grade is A+")
    elif percent >= 80:
        print("Your Grade is A")
    elif percent >= 70:
        print("Your Grade is B")
    elif percent >= 60:
        print("Your Grade is C")
    elif percent >= 50:
        print("Your Grade is D")
    else:
        print("Your Grade is F")
