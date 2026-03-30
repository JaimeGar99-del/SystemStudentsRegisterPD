from students_function import *
# software que permita registar estudiantes con el formato 
list_students =[]
# User options menu in a while loop while the user does not enter the exit option
option = 0
while option != 6:
    print("\n Student registration system")
    print("Select option for continue")
    print("   1. New Student register")
    print("   2. Show the list of students")
    print("   3. Search student")
    print("   4. update student data")
    print("   5. Delete student")
    print("   6. Leave of the program")
    option = int(input("Select option for continue example(1): "))
    if option == 1:
        add_student(list_students)
    elif option == 2:
        show_all_students(list_students)
    elif option == 3:
        find_student(list_students)
    elif option == 4:
        update_student(list_students)
    elif option == 5:
        delete_student(list_students)
    elif option == 6:
        pass
    else:
        print("invalid option in the input, try again")

print("good bye")