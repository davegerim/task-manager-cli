import json
from datetime import datetime

TASK_FILE = "tasks.json"


def load_tasks():
    try:
        with open(TASK_FILE, "r") as file:
            return json.load(file)
    except:
        return []


def save_tasks(tasks):
    with open(TASK_FILE, "w") as file:
        json.dump(tasks, file, indent=4)

def add_task(tasks):
    title = input("Enter task title: ")
    priority = input("Enter priority (low, medium, high): ")
    deadline = input("Enter deadline (YYYY-MM-DD): ")

    task = {
        "title": title,
        "priority": priority,
        "deadline": deadline,
        "completed": False
    }

    tasks.append(task)
    save_tasks(tasks)
    print("✅ Task added!")
def view_tasks(tasks):
    if not tasks:
        print("No tasks found.")
        return

    for i, task in enumerate(tasks):
        status = "✔" if task["completed"] else "❌"
        print(f"{i+1}. {task['title']} | {task['priority']} | {task['deadline']} | {status}")    
def complete_task(tasks):
    view_tasks(tasks)
    index = int(input("Enter task number to mark complete: ")) - 1

    if 0 <= index < len(tasks):
        tasks[index]["completed"] = True
        save_tasks(tasks)
        print("✅ Task completed!")
    else:
        print("Invalid choice")
import csv

def export_csv(tasks):
    with open("tasks.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Title", "Priority", "Deadline", "Completed"])

        for task in tasks:
            writer.writerow([
                task["title"],
                task["priority"],
                task["deadline"],
                task["completed"]
            ])

    print("✅ Exported to tasks.csv")
def main():
    tasks = load_tasks()

    while True:
        print("\n--- Task Manager ---")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Complete Task")
        print("4. Export to CSV")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            complete_task(tasks)
        elif choice == "4":
            export_csv(tasks)
        elif choice == "5":
            break
        else:
            print("Invalid option")


if __name__ == "__main__":
    main()            