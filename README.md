# Student registration system

### Simple registration system for students, with their ID, NAME, AGE, PROGRAM, and STATUS
---
## Project Structure
```
SystemRegisterStudents/
├── app.py              # Main menu and control loop
├── student_funtions.py # Operation CRUD

```
---

## Requirements

- Python 3.6 or higher
- No external dependencies required (only the standard library)

---



## How to run

```bash
python3 app.py
```

Upon starting, the main menu is displayed with the following options:

```
Student registration system
Select option for continue
 1. New student register
 2. Show the List of student
 3. Search student
 4. Update student data
 5. Delete student
 5. Leve of the program

```
---
## Functionalities

### 1. add_student
Request student data such as ID, name, age, program, and status
### 2. Show_ all_students
Displays the list of students by their ID, name, age, program, and status
### 3. find_student
Search for the student by ID or name, regardless of case, and if found, print it; otherwise, indicate that it does not exist.
## 4. Update_student
The system asks the student whose information you want to update. If it cannot be found, it notifies the system. If it exists, it allows you to modify the fields of ID, name, age, program, and status. Any field you do not want to modify can be skipped.
## 5. Delete_student
Remove a student from the list after requesting explicit confirmation from the user (YES/NOT).

## Data Structure

The LIST is represented as a list of dictionaries in RAM:

```python
list_students = [

{ 'id': new_id_student,
'name': new_name_student,
'age': new_age_student,
'program': program_of_student,
'status': status_student}
]
The data only persists during the session.
```

### Link al repositorio: [SIS](https://github.com/JaimeGar99-del/SistemaDeInvetario)

## Authors
### Dev
| Nombre |
|---|
| Jaime Rafael Garcia Corcho |