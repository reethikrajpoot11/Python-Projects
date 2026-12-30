with open("tasks.txt", "r") as f:
    tasks = f.readlines()
for index in range(len(tasks)):
    tasks[index]=tasks[index].strip()

choice = "y"
while choice == "y":
    b = input("Write 1 for adding, 2 for deleting, 3 for updating, 4 for viewing: ")
    if b == "1":
        a = input("Type your task that you want to add: ")
        tasks.append(a)
        with open("tasks.txt", "a") as myfile:
            myfile.write(f"{a}\n")
    elif b == "2":
        c = input("Type your task that you want to remove: ")
        try:
            tasks.remove(c)
            with open("tasks.txt", "w") as myfile:
                for task in tasks:
                    myfile.write(f"{task}\n")
        except ValueError:
            print("You are trying to delete wrong item.")
    elif b == "3":
        d = input("Type your task name that you want to update: ")
        e = input("Type your task that you want to update: ")
        try:
            pos=tasks.index(d)
            tasks[pos]=e
            with open("tasks.txt", "w") as myfile:
                for task in tasks:
                    myfile.write(f"{task}\n")
        except ValueError:
            print("You are trying to update wrong item.")
    elif b == "4":
        if not tasks:
            print("Your task list is empty.")
        else:
            for index, task in enumerate(tasks, start=1):
                print(index, task)
    else:
        print("Invalid Input!")   
    choice = input("Do you want to add, remove, update or view (y/n)? ").lower()
