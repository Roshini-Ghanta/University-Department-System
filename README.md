# University Department System

**Author:** Roshini Ghanta  
**Student ID:** GH1060113  
**Module:** B100 Python Programming

## Purpose
A menu-driven program using python, useful for storing records regarding student registration, courses included, registration of instructors and checking student's grades.

## Instructions for installation and execution
Before cloning this repository or downloading these files, make sure to have Python 3.8++ installed in your system.

### Steps to run
1. *Clone the repository.*
```bash
git clone https://github.com/Roshini-Ghanta/University-Department-System.git
```

2. *Navigate into the project folder.*
```bash
cd University-Department-System
```

3. *Run the main program.*
```bash
python main.py
```
*(Use `python3 main.py` for macOS/Linux)*


## Example usage
**After running the main file, you will be presented with the following menu:-** 
```text
Welcome!
############ University Department System Menu ###########
1. Register a Student
2. Display student data
3. Unregister a student
4. Add a course
5. Display the courses added
6. Remove a course
7. Choose a course
8. Display the courses you have chosen
9. Unregister to a course
10. Register a Professor
11. Display professor data
12. Unregister a professor
13. Assign a professor to a course
14. Display assigned courses
15. Remove an assigned course
16. Register student with grade
17. Display the students registered with grades
18. Check if you passed a course
19. Graduate a student
20. End
Enter your choice(1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20): 
```

### Registering a Student 
```text
Enter your choice(1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20): 1
Enter your first name: Jane
Enter your last name: Doe
Enter your age: 18
Enter your ID number (starts with GH): GH1234567
Enter your email address: Jane.Doe@gmail.com
Student registered.
```

## List of key features and files

### Key features
- **Student Management:** verifies student information before adding their records into the file containing students.
- **Courses Management:** checks course code before adding course details in course file, also lets registered student choose a course.
- **Instructor Management:** checks professor information before adding professor records in professor file, also assigns a course to a registered professor.
- **Enrollment Management:** user can register a student and enter their marks in a course, a method checks if student has passed in that course and can also graduate.

### Files
- **main.py:** main file that contains the menu and takes user inputs.
- **Uni_sys_classes.py:** an important file that contain the four main classes, namely Student, Course, Instructor and Enrollment, with various methods which perform different functions.
- **".txt" files *(auto-generated during runtime)*:** This system generates 6 crucial files, namely courses_info.txt, professor_courses_info.txt, professor_info.txt, student_courses_info.txt, student_grades_info.txt, student_info.txt. All these files store different kinds of university records.