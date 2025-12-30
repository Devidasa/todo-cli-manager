tasks = []

def show_menu():
    print("\n1. Add Task")
    print("2. View Tasks")
    print("3. Exit")

def main():
    while True:
        show_menu()
        choice = input("Enter choice: ")
        if choice == "3":
            break

if __name__ == "__main__":
    main()
