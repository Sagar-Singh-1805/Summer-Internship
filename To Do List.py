tasks = []

def show_tasks():
    if not tasks:
        print("No tasks in the list.")
    else:
        for i, task in enumerate(tasks, start=1):
            status = "✓" if task["done"] else "✗"
            print(f"{i}. [{status}] {task['title']}")

def add_task():
    task = input("Enter the new task: ")
    tasks.append({"title": task, "done": False})

def mark_done():
    show_tasks()
    idx = int(input("Which task is done? Enter number: ")) - 1
    if 0 <= idx < len(tasks):
        tasks[idx]["done"] = True

def remove_task():
    show_tasks()
    idx = int(input("Which task to remove? Enter number: ")) - 1
    if 0 <= idx < len(tasks):
        tasks.pop(idx)

while True:
    print("\n1. Add Task\n2. Show Tasks\n3. Mark Done\n4. Remove Task\n5. Exit")
    choice = input("Choose an option: ")
    if choice == "1":
        add_task()
    elif choice == "2":
        show_tasks()
    elif choice == "3":
        mark_done()
    elif choice == "4":
        remove_task()
    elif choice == "5":
        break