tasks = []
# NEW: read saved tasks into the list
def load_tasks():
    with open("todo.txt", "r") as file:
        for line in file:
            tasks.append(line.strip())

# NEW: write th whole list into the file
def save_tasks():
    with open("todo.txt", "w") as file:
        for task in tasks:
            file.write(task + "\n")

def add_tasks(task):
    tasks.append(task)
    save_tasks() # NEW
    print(f"Added: {task}")


def show_tasks():
    if len(tasks) == 0:
        print("No tasks yet.")
    else:
        for i in range(len(tasks)):
            print(f"{i + 1}. {tasks[i]}")

def done_task():
    if len(tasks) == 0:
        print("No tasks to finish.")
        return
    show_tasks()
    number = int(input("Which number is done? "))
    finished = tasks.pop(number - 1)
    save_tasks() # NEW
    print(f"Done: {finished}")

load_tasks() # NEW: runs once, before the menu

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
