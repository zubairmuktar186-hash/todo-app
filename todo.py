# todo.py - Simple To-Do List Application

todo_list = []

def add_todo(title, date):
    todo = {"title": title, "date": date}
    todo_list.append(todo)
    print(f"✅ Added: {title} ({date})")

def view_todos():
    if not todo_list:
        print("📭 No todos found.")
    else:
        print("\n📝 Your To-Do List:")
        for idx, todo in enumerate(todo_list, start=1):
            print(f"{idx}. {todo['title']} - {todo['date']}")

def delete_todo(index):
    if 0 <= index < len(todo_list):
        removed = todo_list.pop(index)
        print(f"🗑 Deleted: {removed['title']} ({removed['date']})")
    else:
        print("❌ Invalid index!")

def delete_all_todos():
    todo_list.clear()
    print("🗑 All todos deleted!")

def main():
    while True:
        print("\n===== To-Do Application =====")
        print("1. Add To-Do")
        print("2. View To-Do List")
        print("3. Delete a To-Do")
        print("4. Delete All To-Dos")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            title = input("Enter To-Do Title: ")
            date = input("Enter Date (YYYY-MM-DD): ")
            add_todo(title, date)

        elif choice == "2":
            view_todos()

        elif choice == "3":
            view_todos()
            if todo_list:
                index = int(input("Enter the index of To-Do to delete: ")) - 1
                delete_todo(index)

        elif choice == "4":
            delete_all_todos()

        elif choice == "5":
            print("👋 Exiting To-Do Application. Goodbye!")
            break

        else:
            print("❌ Invalid choice, please try again.")

if _name_ == "_main_":
    main()
