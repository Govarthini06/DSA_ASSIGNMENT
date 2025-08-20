class Student:
    def __init__(self, roll_no, name, department, cgpa):
        self.roll_no = roll_no
        self.name = name
        self.department = department
        self.cgpa = cgpa
        self.next = None

class StudentLinkedList:
    def __init__(self):
        self.head = None

    def add_student(self, roll_no, name, department, cgpa):
        new_student = Student(roll_no, name, department, cgpa)
        if self.head is None:
            self.head = new_student
            print("Student added successfully!")
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_student
        print("Student added successfully!")

    def delete_student(self, roll_no):
        current = self.head
        if current is None:
            print("No records found!")
            return
        if current.roll_no == roll_no:
            self.head = current.next
            print(f"Student with Roll No {roll_no} deleted successfully!")
            return
        prev = None
        while current and current.roll_no != roll_no:
            prev = current
            current = current.next
        if current is None:
            print(f"Student with Roll No {roll_no} not found!")
            return
        prev.next = current.next
        print(f"Student with Roll No {roll_no} deleted successfully!")

    def search_student(self, roll_no):
        current = self.head
        while current:
            if current.roll_no == roll_no:
                print("\nStudent Found:")
                print(f"Roll No   : {current.roll_no}")
                print(f"Name      : {current.name}")
                print(f"Department: {current.department}")
                print(f"CGPA      : {current.cgpa}\n")
                return
            current = current.next
        print(f"Student with Roll No {roll_no} not found!")

    def display_students(self):
        if self.head is None:
            print("No student records found!")
            return
        print("\n--- Student Records ---")
        current = self.head
        while current:
            print(f"Roll No   : {current.roll_no}")
            print(f"Name      : {current.name}")
            print(f"Department: {current.department}")
            print(f"CGPA      : {current.cgpa}")
            print("-" * 30)
            current = current.next

def menu():
    system = StudentLinkedList()
    while True:
        print("\n===== Student Record Management System =====")
        print("1. Add Student")
        print("2. Delete Student")
        print("3. Search Student")
        print("4. Display All Students")
        print("5. Exit")
        choice = input("Enter your choice: ")
        if choice == '1':
            roll_no = int(input("Enter Roll Number: "))
            name = input("Enter Name: ")
            department = input("Enter Department: ")
            cgpa = float(input("Enter CGPA: "))
            system.add_student(roll_no, name, department, cgpa)
        elif choice == '2':
            roll_no = int(input("Enter Roll Number to Delete: "))
            system.delete_student(roll_no)
        elif choice == '3':
            roll_no = int(input("Enter Roll Number to Search: "))
            system.search_student(roll_no)
        elif choice == '4':
            system.display_students()
        elif choice == '5':
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice! Please try again.")

if __name__ == "__main__":
    menu()
