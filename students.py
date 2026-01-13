FILE_NAME = "students.txt"

def add_student():
    sid = input("Enter Student ID: ")
    name = input("Enter Name: ")
    marks = input("Enter Marks: ")

    with open(FILE_NAME, "a") as f:
        f.write(f"{sid},{name},{marks}\n")
    print("✅ Student Added")

def view_students():
    print("\nID\tName\tMarks")
    print("-" * 30)
    try:
        with open(FILE_NAME, "r") as f:
            for line in f:
                sid, name, marks = line.strip().split(",")
                print(f"{sid}\t{name}\t{marks}")
    except FileNotFoundError:
        print("No records found")

def search_student():
    sid = input("Enter Student ID to search: ")
    found = False
    with open(FILE_NAME, "r") as f:
        for line in f:
            data = line.strip().split(",")
            if data[0] == sid:
                print("Student Found:", data)
                found = True
    if not found:
        print("❌ Student not found")

def delete_student():
    sid = input("Enter Student ID to delete: ")
    lines = []
    found = False

    with open(FILE_NAME, "r") as f:
        lines = f.readlines()

    with open(FILE_NAME, "w") as f:
        for line in lines:
            if line.split(",")[0] != sid:
                f.write(line)
            else:
                found = True

    print("🗑 Student Deleted" if found else "❌ Student not found")

def menu():
    while True:
        print("\n--- Student Management System ---")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            break
        else:
            print("Invalid choice")

menu()
