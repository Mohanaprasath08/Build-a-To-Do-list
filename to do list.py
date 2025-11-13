
# todo_simple.py — a minimal to-do list manager

tasks = []

def add_task(description: str) -> None:
    """Add a non-empty task; strips surrounding whitespace."""
    desc = description.strip()
    if not desc:
        print("Cannot add an empty task.")
        return
    tasks.append(desc)
    print(f"Added: {desc}")

def view_tasks() -> None:
    """Print all tasks with 1-based indexes."""
    if not tasks:
        print("No tasks yet.")
        return
    print("Your tasks:")
    for i, t in enumerate(tasks, start=1):
        print(f"{i}. {t}")

def main() -> None:
    while True:
        print("\nSimple To-Do\n1) Add task\n2) View tasks\n3) Quit")
        choice = input("Choose: ").strip()
        if choice == '1':
            desc = input("Task description: ")
            add_task(desc)
        elif choice == '2':
            view_tasks()
        elif choice == '3':
            print("Bye!")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
