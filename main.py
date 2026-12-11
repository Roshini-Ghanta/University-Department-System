""" University Department System
Author: Roshini Ghanta 
Student ID: GH1060113 """


# MAIN FUNCTION
import Uni_sys_classes as uni
def main():
    """ This function has the menu to execute different methods in classes """
    student_implementer = uni.Student()   # Making instance objects
    course_implementer = uni.Course()
    instructor_implementer = uni.Instructor()
    enrollment_implementer = uni.Enrollment()

    while True:
        print("Welcome!")
        print('############ University Department System Menu ###########')
        print('1. Register a Student')
        print('2. Display student data')
        print('3. Unregister a student')
        print('4. Add a course')
        print('5. Display the courses added')
        print('6. Remove a course')
        print('7. Choose a course')
        print('8. Display the courses you have chosen')
        print('9. Unregister to a course')
        print('10. Register a Professor')
        print('11. Display professor data')
        print('12. Unregister a professor')
        print('13. Assign a professor to a course')
        print('14. Display assigned courses')
        print('15. Remove an assigned course')
        print('16. Register student with grade')
        print('17. Display the students registered with grades')
        print('18. Check if you passed a course')
        print('19. Graduate a student')
        print('20. End')

        choice = input(
            'Enter your choice(1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20): ')

        if choice == '1':
            first_name = input('Enter your first name: ')
            last_name = input('Enter your last name: ')

            try:
                age = int(input('Enter your age: '))
                if not uni.Student.verify_age(age):
                    print('Please enter a valid age!')
                    continue    # Jumps back to menu
            except ValueError:
                print("Please enter a number only.")
                continue

            id_number = input('Enter your ID number (starts with GH): ')
            if not uni.Student.verify_student_number(id_number):
                print('Please enter a valid student number!')
                continue

            email_address = input('Enter your email address: ')
            if not uni.Student.verify_student_email(email_address):
                print('Please enter a valid email address!')
                continue

            student = uni.Student(first_name, last_name,
                                  age, id_number, email_address)
            student.register_student(
                first_name, last_name, age, id_number, email_address)
            print('Student registered.')

        elif choice == '2':
            uni.Student.display_students()

        elif choice == '3':
            student_name = input(
                'Enter the full name of student you want to unregister: ')
            student_implementer.unregister_student(student_name)

        elif choice == '4':
            try:
                course_code = int(input('Enter a course code: '))
                if not uni.Course.verify_course_code(course_code):
                    print('Please enter a valid course code')
                    continue

                course_name = input('Enter the course name: ')
                credits = int(input('Enter the credits: '))
            except ValueError:
                print('Please enter numbers only.')
                continue

            course = uni.Course(course_code, course_name, credits)
            course.register_courses(course_code, course_name, credits)
            print('Course added to course file.')

        elif choice == '5':
            uni.Course.display_courses()

        elif choice == '6':
            removed_course = input('Enter the course you want to remove: ')
            course_implementer.remove_course(removed_course)

        elif choice == '7':
            student_number = input('Please enter your student number: ')
            course_implementer.check_student_number(student_number)

        elif choice == '8':
            uni.Course.display_chosen_courses()

        elif choice == '9':
            student_number = input('Please enter your student number: ')
            course_implementer.unselect_course(student_number)

        elif choice == '10':
            fname = input('Enter the first name: ')
            lname = input('Enter the last name: ')

            prof_email = input('Enter the email address: ')
            if not uni.Instructor.verify_email(prof_email):
                print('Please enter a valid email.')
                continue

            prof_id = input('Enter the professor ID (start with PROF): ')
            if not uni.Instructor.verify_prof_id(prof_id):
                print('Please enter a valid ID.')
                continue

            instructor = uni.Instructor(fname, lname, prof_id, prof_email)
            instructor.register_prof(fname, lname, prof_id, prof_email)
            print('Professor registered.')

        elif choice == '11':
            instructor_implementer.display_professors()

        elif choice == '12':
            prof_name = input(
                'Enter the full name of professor you want to unregister: ')
            instructor_implementer.remove_professor(prof_name)

        elif choice == '13':
            professor_name = input('Enter the professor full name: ')
            class_name = input(
                'Enter the course you want this professor assigned in: ')
            instructor_implementer.assign_course(professor_name, class_name)

        elif choice == '14':
            instructor_implementer.display_assigned_courses()

        elif choice == '15':
            prof_name = input('Enter the full name of professor: ')
            course_name = input('Enter the course name: ')
            instructor_implementer.remove_assigned_courses(
                prof_name, course_name)

        elif choice == '16':
            student_id = input('Please enter your student number: ')
            course_name = input(
                'Please enter the course you have registered in: ')
            enrollment_implementer.check_student_in_course(
                student_id, course_name)

        elif choice == '17':
            enrollment_implementer.display_register_student_with_grade()

        elif choice == '18':
            full_name = input('Please enter your full name: ')
            enrollment_implementer.check_student_passed(full_name)

        elif choice == '19':
            full_name = input(
                'Please enter the full name of a student that you want to graduate: ')
            enrollment_implementer.graduate_student(full_name)

        elif choice == '20':
            print('############# Thank you ####################')
            break

        else:
            print('Invalid choice. Please choose a number only from 1 to 20.')


if __name__ == '__main__':
    main()