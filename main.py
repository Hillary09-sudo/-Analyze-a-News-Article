from task_manager.task_utils import add_task, mark_task_as_complete, view_pending_tasks, calculate_progress, tasks

# Define the main function
def main():
    while True:
        print("Task Management System")
        print("1. Add Task")
        print("2. Mark Task as Complete")
        print("3. View Pending Tasks")
        print("4. View Progress")
        print("5. Exit")
        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            title = input("Title: ")
            description = input("Description (optional): ")
            due_date = input("Due date (YYYY-MM-DD): ")
            add_task(title, description, due_date)
        elif choice == "2":
            if not tasks:
                print("No tasks available.")
            else:
                for i, t in enumerate(tasks, start=1):
                    status = "Done" if t.get("completed") else "Pending"
                    print(f"{i}. {t['title']} - {status}")
                try:
                    idx = int(input("Enter task number to mark complete: "))
                    mark_task_as_complete(idx)
                except ValueError:
                    print("Please enter a valid integer.")
        elif choice == "3":
            view_pending_tasks()
        elif choice == "4":
            prog = calculate_progress()
            print(f"Progress: {prog}%")
        elif choice == "5":
            print("Exiting the program...")
            break
        else:
            print("Invalid choice. Please try again.")
        
if __name__ == "__main__":
    main()
