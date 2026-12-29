from task_manager import add_task, remove_task, display_tasks


# Main function
def main():
    tasks = []

    while True:
        print("\n--- To-Do List Menu ---")
        print("1. Add Task")
        print("2. Remove Task")
        print("3. Display Tasks")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            task = input("Enter task to add: ")
            category = input("Enter task category: ")
            due_date = input("Enter deadline (YYYY-MM-DD): ")

            if add_task(tasks, task, category, due_date):
                print("Task '{}' added successfully.".format(task.strip()))
            else:
                print("Invalid input! Please enter task, category and valid date.")

        elif choice == '2':
            print(display_tasks(tasks))

            if tasks:
                try:
                    task_number = int(input("Enter task number to remove: "))

                    removed_task = remove_task(tasks, task_number)

                    if removed_task is not None:
                        print("Task '{}' removed successfully.".format(
                            removed_task["task"]
                        ))
                    else:
                        print("Task number not found.")

                except ValueError:
                    print("Please enter a valid number.")

        elif choice == '3':
            print(display_tasks(tasks))

        elif choice == '4':
            print("Exiting...")
            break

        else:
            print("Invalid choice. Please choose again.")


# Call the main function
if __name__ == "__main__":
    main()