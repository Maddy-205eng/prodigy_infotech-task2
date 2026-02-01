task_list = []

while True:
    print("\n--- TASK LIST ---")
    print("1. Add Task")
    print("2. Edit Task")
    print("3. Delete Task")
    print("4. Exit")

    choice = input("Choose option: ")

    if choice == '1':
        task = input("Enter new task: ")
        task_list.append(task)
        print("Task added")

    elif choice == '2':
        if len(task_list) == 0:
            print("No tasks to edit")
        else:
            for i in range(len(task_list)):
                print(i+1, task_list[i])
            num = int(input("Enter task number to edit: ")) - 1
            if 0 <= num < len(task_list):
                task_list[num] = input("Enter updated task: ")
                print("Task updated")
            else:
                print("Invalid number")

    elif choice == '3':
        if len(task_list) == 0:
            print("No tasks to delete")
        else:
            for i in range(len(task_list)):
                print(i+1, task_list[i])
            num = int(input("Enter task number to delete: ")) - 1
            if 0 <= num < len(task_list):
                task_list.pop(num)
                print("Task deleted")
            else:
                print("Invalid number")

    elif choice == '4':
        print("Exiting program")
        break

    else:
        print("Wrong choice")
