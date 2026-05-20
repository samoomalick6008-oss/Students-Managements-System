# Student Management System

students = []


def add_student():
    roll = input("Enter Roll Number: ")
    name = input("Enter Student Name: ")
    marks = input("Enter Student Marks: ")

    student = {
        "Roll": roll,
        "Name": name,
        "Marks": marks
    }

    students.append(student)
    print("\nStudent Added Successfully!\n")



def view_students():
    if len(students) == 0:
        print("\nNo Student Records Found!\n")
    else:
        print("\n===== Student Records =====")

        for student in students:
            print(f"Roll No : {student['Roll']}")
            print(f"Name    : {student['Name']}")
            print(f"Marks   : {student['Marks']}")
            print("-------------------------")



def search_student():
        print("\nInvalid Choice! Try Again\n")