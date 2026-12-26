d = "y"
while d == "y":
    a = float(input("Type First number: "))
    b = float(input("Type Second number: "))
    c = input("Type + for addition, - for subtraction, * for multiplication, / for division, // for floor division, ** for exponent, % for modulus: ")

    match c:
        case "+":
            print(f"{a} + {b} = {a+b}")
        case "-":
            print(f"{a} - {b} = {a-b}")
        case "*":
            print(f"{a} * {b} = {a*b}")
        case "/":
            if b == 0:
                print("Denominator cannot be 0")
            else:
                print(f"{a} / {b} = {a/b}")
        case "//":
            if b == 0:
                print("Denominator cannot be 0")
            else:
                print(f"{a} // {b} = {a//b}")
        case "**":
            print(f"{a} ** {b} = {a**b}")
        case "%":
            if b == 0:
                print("Denominator cannot be 0")
            else:
                print(f"{a} % {b} = {a%b}")
        case _:
            print("Invalid Operator")

    d = input("Do you want to continue (y/n) = ").lower()
    if d == "n":
        print("Thank You, Hope you received your answers!")
        break
