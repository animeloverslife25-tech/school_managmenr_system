class student:
    def __init__(self, student_id, name, marks):
        self.student_id = student_id
        self.name = name
        self.marks = marks

    def get_grades(self):
        if self.marks >= 90:
            return "A"
        elif self.marks >= 80:
            return "B"
        elif self.marks >= 70:
            return "C"
        elif self.marks >= 60:
            return "D"
        else:
            return "F"

    def display(self):
        print(
            f"ID: {self.student_id} | Name: {self.name} | "
            f"Marks: {self.marks} | Grade: {self.get_grades()}"
        )


class student_management_system:
    def __init__(self):
        self.student = []

    def add_student(self):
        student_id = input("enter student ID:")

        for s in self.student:
            if s.student_id == student_id:
                print("Student ID already exists!")
                return

        name = input("Enter student name:")

        try:
            marks = float(input("enter students marks"))
            if marks < 0 or marks > 100:
                print("Marks must be between 0 and 100!")
                return
        except ValueError:
            print("Please enter valid numeric marks!")
            return

        new_student = student(student_id, name, marks)
        self.student.append(new_student)
        print("Student added successfully!")

    def veiw_student(self):
        if not self.student:
            print("No students found!")
            return
        print("\n===== STUDENT RECORDS =====")
        for s in self.student:
            s.display()

    def search_student(self):
        student_id = input("Enter student ID to search: ")
        for s in self.student:
            if s.student_id == student_id:
                print("student found!")
                s.display()
                return
        print("student not found!")

    def update_student(self):
        student_id = input("Enter student ID to update: ")

        for s in self.student:
            if s.student_id == student_id:
                print("1. Update Name")
                print("2. Update Marks")
                choice = input("Choose an option: ")

                if choice == "1":
                    s.name = input("Enter new name: ")
                elif choice == "2":
                    try:
                        marks = float(input("Enter new marks: "))
                    except ValueError:
                        print("Please enter valid numeric marks!")
                        return
                    if not 0 <= marks <= 100:
                        print("Marks must be between 0 and 100!")
                        return
                    s.marks = marks
                else:
                    print("Invalid choice!")
                    return

                print("Student updated successfully!")
                return

        print("Student not found!")

    def delete_student(self):
        student_id = input("Enter student ID to delete: ")

        for s in self.student:
            if s.student_id == student_id:
                self.student.remove(s)
                print("Student deleted successfully!")
                return

        print("Student not found!")


sms = student_management_system()

while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        sms.add_student()
    elif choice == "2":
        sms.veiw_student()
    elif choice == "3":
        sms.search_student()
    elif choice == "4":
        sms.update_student()
    elif choice == "5":
        sms.delete_student()
    elif choice == "6":
        print("Exiting Student Management System...")
        break
    else:
        print("Invalid choice! Try again.")
