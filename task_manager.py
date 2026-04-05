tasks = []
while True:
    print("\n--- Task Manager ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Tasks")
    print("4. Delete Tasks")
    print("5. Exit")
    choice = input("Enter your choice:")
    if choice == "1":
        task = input("Enter task:")
        tasks.append(task)
        print("Task added!")
    elif choice == "2":
        print("\nYour Tasks:")
        for i,task in enumerate(tasks):
            print(i + 1,task)
    elif choice == "3":
        index = int(input("Enter task number to delete:"))-1
        if 0 <= index < len(tasks):
            new_task = input("Enter new task:")
            tasks[index]=new_task
            print("Task Updated!")
        else:
            print("Invalid task number") 
    elif choice == "4":
        index = int(input("Enter task number to delete:"))-1
        if 0 <= index < len(tasks):
            tasks.pop(index)
            print("Tasks Deleted!")
        else:
             print("Invalid task number") 
    elif choice == "5":
        print("exiting...")
        break
    else:
        print("Invalid Choice")