exp = []
total = 0
res = "y"
categories = {
    "1" : "Food",
    "2" : "Transport",
    "3" : "Shopping",
    "4" : "Entertainment",
    "5" : "Bills",
    "6" : "Other"
}
category_totals = {

}
for category in categories.values():
    category_totals[category] = 0
while res == "y":
    name = input("Name of the item you purchased: ")
    amount = float(input("Amount of the item you purchased: "))
    for key, value in categories.items():
        print(key, value)
    opt = True
    while opt == True:
        category = input("Category of the item you purchased: ")
        if category in categories:
            category = categories[category]
            opt = False
        else:
            print("Choose the right option!")
            opt = True
    expense = {
        "name" : name,
        "amount" : amount,
        "category": category
    }

    exp.append(expense)
    res = input("Do you want to add more in the list (y/n)").lower()
for item in exp:
    print(item["name"])
    print(item["amount"])
    print(item["category"])
    total = total+item["amount"]
    
print(f"Total amount you spend is {total}")
for expen in exp:
    a = expen["category"]
    category_totals[a]= category_totals[a] + expen["amount"]
for key, value in category_totals.items():
    print(f"You spent {key} on {value}")
