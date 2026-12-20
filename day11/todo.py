tasks = []

def add_tasks(task):
    tasks.append(task)
    print(f"Added: {task}")

def show_tasks():
    if len(tasks) == 0:
        print("No tasks yet.")
    else:
        for i in range(len(tasks)):
            print(f"{i + 1}. {tasks[i]}")

def done_task():
    if len(tasks) ==0:
        print("No task to finish.")
        return
    show_tasks()
    number = int(input("Which number is done? "))
    finished = tasks.pop(number - 1)
    print(f"Done: {finished}")

while True:
    choice = input("(a)dd, (s)how, (d)one, (q)uit: ").lower()
    if choice == "a":
        task = input("New task: ")
        add_tasks(task)
    elif choice == "s":
        show_tasks()
    elif choice == "d":
        done_task()
    elif choice == "q":
        print("Bye!")
        break 
    else:
        print("Unknown choice.")
