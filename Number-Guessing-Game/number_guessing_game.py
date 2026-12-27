import random
print("Welcome to the number guessing game!")
c="y"

while c == "y":
    a = random.randint(1, 100)
    b=0
    while b != a:
        b = int(input("Enter your number between 1 and 100: "))
        if b < 1 or b > 100:
            print("Invalid Value!")
            continue
        if a == b:
            print("You are correct!")
        elif a > b:
            print("Too Low!")
        elif a < b:
            print("Too High!")
    c = input("Do you want to play again (y/n)? ").lower()
print("Thank You for playing!")
