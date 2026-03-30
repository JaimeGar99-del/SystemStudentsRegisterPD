#   Function to add students, requesting id, name, age, program, status
def add_student(list_students):

    # define the variable empty
    new_id_student = ""
    # check loop to ensure that the fields are not empty and match the data type
    while new_id_student == "":
        new_id_student = input("add id student example(1000000000): ").strip()
        if new_id_student == "":
            print("The ID is empty, please enter again")
        elif not new_id_student.replace('.', '',1).isnumeric():
            print("The student ID must be numeric, please enter again")
            new_id_student = ""
        else:
            print(f"The student's ID is: {new_id_student}")

    # define the variable empty
    new_name_student = ""
    # check loop to ensure that the fields are not empty and match the data type
    while new_name_student == "":
        new_name_student = input("add name student: ").upper().strip()
        if new_name_student == "":
            print("The name field is empty, please enter again.")
        elif new_name_student.isnumeric():
            print("The student's name cannot be numeric, please enter again")
            new_name_student = ""
        else:
            print(f"The student's name is: {new_name_student}")

    # define the variable empty
    new_age_student = ""
    # check loop to ensure that the fields are not empty and match the data type
    while new_age_student == "":
        new_age_student = input("add age student: ").strip()
        if new_age_student == "":
            print(" The age field is empty, please enter again")
        elif not new_age_student.replace('.', '',1).isnumeric():
            print(" The student's age must be numerical, please enter again")
            new_age_student = ""
        else:
            print(f" The student's age is: {new_age_student}")

    # define the variable empty
    program_of_student = ""
    # check loop to ensure that the fields are not empty and match the data type
    while program_of_student == "":
        program_of_student = input("add program student: ").upper().strip()
        if program_of_student == "":
            print(" The program is empty, please log in again")
        elif program_of_student.isnumeric():
            print(" The student program cannot be numeric, please enter again")
            program_of_student = ""
        else:
            print(f"The student program is: {program_of_student}")

    # define the variable empty
    status_student = ""
    # check loop to ensure that the fields are not empty and match the data type
    while status_student == "":
        status_student = input("add status student example( Active or Inactive): ").upper().strip()
        if status_student == "":
            print(" The status is empty, please log in again")
        elif program_of_student.isnumeric():
            print("The student status cannot be numeric, please enter again")
            program_of_student = ""
        else:
            print(f"The student's status is: {status_student}")

    # dictionary with the information of student.
    register_student ={
        'id': new_id_student,
        'name': new_name_student,
        'age':new_age_student,
        'program': program_of_student,
        'status': status_student
        }
    
    list_students.append(register_student)
    print("Student successfully registered")

    # Function to display all registered students 
def show_all_students(list_students):
    print("LIST OF STUDENTS")
    # We check that the list is not empty; if it is, it notifies us; otherwise, it shows the list of students.
    if len(list_students) == 0:
        print("The student list is empty; there are no registered students.")
    else:
        for register_student in list_students:
            print(f"ID STUDENT: {register_student['id']} NAME STUDENT: {register_student['name']} AGE STUDENT: {register_student['age']} PROGRAM STUDENT: {register_student['program']}, STATUS: {register_student['status']}")
    # Function to search for a student in the list; if it's not there, it will notify you.
def find_student(list_students):
    search_student = input("Enter the ID or name of the student you wish to find: ").strip()
    if search_student == '':
        print("THE INPUT IS EMPTY")
        return
    
    for register_student in list_students:
        if register_student['name'].lower() == search_student.lower() or register_student['id'] == search_student:
            print(f"ID STUDENT: {register_student['id']} NAME STUDENT: {register_student['name']} AGE STUDENT: {register_student['age']} PROGRAM STUDENT: {register_student['program']}, STATUS: {register_student['status']}")
            return
    print(f"The student '{search_student}' was not found")
    # Function to update student data, allowing you to skip fields you don't want to modify; if there is an input error, you are notified and the field is requested again.
def update_student(list_students):
    search_student = input("Enter the ID or name of the student you wish to update: ").strip()
    if search_student == '':
        print("THE INPUT CANNOT BE EMPTY: ")
        return
    student_found = None
    for register_student in list_students:
        if register_student['name'].lower() == search_student.lower() or register_student['id'] == search_student:
            student_found = register_student
            break
    if student_found is None:
        print(f"The student '{search_student}' does not exist in the student list")
        return
    
    print("Enter student ID update (Enter for the skip): ")
    id_input = input().strip()
    while id_input != '':
        if ' ' in id_input:
            print("The ID must not contain spaces, please enter again")
        elif not id_input.replace('.', '',1).isnumeric():
            print("The ID must be numeric, please enter again")
        else:
            student_found['id'] = int(id_input)
            break
        id_input = input().strip()
    
    print("Enter the name update for student (Enter for the skip): ")
    name_input = input().strip()
    while name_input != '':
        if name_input.isnumeric():
            print("The name must not be numeric, please enter again")
        else:
            student_found['name'] = str(name_input)
            break
        name_input = input().strip()
    
    print("Enter age update for student (Enter for the skip): ")
    age_input = input().strip()
    while age_input != '':
        if ' ' in age_input:
            print("The age field should not have spaces, please enter again")
        elif not age_input.replace('.', '',1).isnumeric():
            print("The age must be numerical, please enter again")
        else:
            student_found['age'] = int(age_input)
            break
        age_input = input().strip()
    
    print("Enter the program update for student (Enter for the skip): ")
    program_input = input().strip()
    while program_input != '':
        if program_input.isnumeric():
            print("lThe program should not be numeric, please enter again")
        else:
            student_found['pogram'] = str(program_input)
            break
        program_input = input().strip()

    print("ingresar update del status para estudiante (Enter for the skip): ")
    status_input = input().strip()
    while status_input != '':
        if status_input.isnumeric():
            print("The program should not be numeric, please enter again")
        else:
            student_found['status'] = str(status_input)
            break
        status_input = input().strip()
    print(f"STUDENT: '{student_found['name']}' Successfully updated.")
    
    # Function to remove students from the list by searching for them using their name or ID
def delete_student(list_students):
    search_student = input("Enter the name or ID of the student you wish to delete: ").strip()
    if search_student == '':
        print("THE INPUT CANNOT BE EMPTY: ")
        return
    for register_student in list_students:
        register_student['name'].lower() == search_student.lower() or register_student['id'] == search_student
        confirmation = input(f"Confirma eliminar '{register_student['name']}'? (YES/NOT): ").strip().upper()
        if confirmation == 'YES':
            list_students.remove(register_student)
            print(f"STUDENT '{search_student}' Succefully deleted")
        else:
            print("OPERACION invalida")
    print(f"The student '{search_student}' was not found in the student list")