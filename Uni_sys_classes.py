''' University Department System Management'''
'''Author: Roshini Ghanta 
   Student ID: GH1060113'''

####################################################################################################################################################################


class Student:

    """ This class stores student information
    Attributes= fname: str, lname: str, age: int, student_number: str, student_email: str, students: dict
    Methods= verify_age(), full_name(), verify_student_email(), verify_student_number(),register_student(),
    unregister_student(), display_students()  """


    # INIALIZATION OF THE ATTRIBUTES
    def __init__(self, fname=None, lname=None, age=None, student_number=None, student_email=None):  # Defaulting to None allows Student() with no arguments

        ''' This method initializes the attributes of the class'''

        self.fname=fname
        self.lname=lname
        self.age=age
        self.student_number=student_number
        self.student_email=student_email
        self.students={}


    # METHODS FOR VERIFICATION
    @staticmethod                                            # method part of class, does not require self to run
    def verify_age(age):

        """ This method check if the age inputted is valid """

        if isinstance(age,int) and age>0 and age<100:
            return True
        else:
            print('Cannot accept this age!')
            return False

    @staticmethod                                              
    def verify_student_number(student_number):

        """ This method checks if the student number inputted is valid """

        if student_number[0:2] != 'GH':
            print('Cannot accept this student number!')
            return False

        else:
            return True

    @staticmethod
    def verify_student_email(student_email):

        """ This method checks the validity of the email provided """

        split_student_email= student_email.split('@')             #splits string and adds it to list

        if split_student_email[-1] == 'gmail.com':
            return True

        else:
            print('Cannot use this email!')
            return False
            
    # METHOD FOR STORING STUDENT DATA
    def register_student(self,fname,lname,age,student_number,student_email):

        """ This method stores the information provided in a dictionary into the file student_info.txt"""

        self.students[student_number] = {
            'name': self.full_name(fname, lname),
            'age': self.age,
            'email': self.student_email
            }

        with open("student_info.txt", "a") as file:
             file.write(str(self.students) + "\n")    # \n makes sure new details go to next line

    # METHOD FOR GENERATING FULL NAME
    def full_name(self, fname, lname):

        """ This method generates the full name of the student """

        return f'{fname} {lname}'

    # METHOD FOR DISPLAYING STUDENT DETAILS
    @staticmethod
    def display_students():

          ''' This method displays all the registered students '''

          try:
            with open("student_info.txt", "r") as file:
                     student_data = file.read()
            if len(student_data) != 0 :
                     print('Students registered:-')
                     print(student_data)
            else:
                     print('File is empty. Please register a student first.') 

          except FileNotFoundError:
             print("File isn't made yet. Please register a student first.")  

    # METHOD FOR REMOVING STORED DATA
    def Unregister_student(self,student_name):

       ''' This method unregisters a student of user's choice '''
       found = False       # False because name isn't found yet

       try:
              with open('student_info.txt','r') as file: 
                     lines=file.readlines()

              with open('student_info.txt','w') as file2:
                     for line in lines:
                            if f"'name': '{student_name}'" not in line:  #overwriting file to remove this student info
                                   file2.write(line)
                            else:
                                   found = True      # True when name is found
              if found == True:
                     print('Student Unregistered')
              else:
                     print('Student not found')   

       except FileNotFoundError:
              print("File isn't made yet. Please register a student first.")
        
 #################################################################################################################################################
class Course:

    '''This class stores course information and registers some courses to a student 
    Attributes= course_code: int,  course_name: str, credits: int, courses: dict, student_courses: dict 
    Methods= verify_course_code(),register_courses(),display_courses(),check_student_number(),choose_courses(),
    display_chosen_courses(),remove_course(), unselect_course()'''


    # INIALIZATION OF THE ATTRIBUTES
    def __init__(self, course_code=None, course_name=None, credits=None):

        ''' This method initializes the attributes of the class '''

        self.course_code= course_code
        self.course_name= course_name
        self.credits= credits
        self.courses={}
        self.student_courses={}

    # METHOD FOR VERIFICATION
    @staticmethod
    def verify_course_code(course_code):

        ''' This method checks the validity of the course code inputted '''

        if (isinstance(course_code,int)):
            return True

        else:
            print('Cannot accept this course code!')
            return False
        
    # METHOD FOR STORING COURSE DETAILS
    def register_courses(self,course_code,course_name,credits):   
         
        ''' This method stores data into a dictionary and adds it to file courses_info.txt '''

        self.courses[self.course_code]={
            'name': self.course_name,
            'credits': self.credits
        }

        with open('courses_info.txt','a') as file2:
            file2.write(str(self.courses) + '\n')

    # METHOD FOR DISPLAYING STORED INFORMATION
    @staticmethod
    def display_courses():
        
        ''' This method displays all details of added courses '''

        try:
            with open("courses_info.txt", "r") as file2:         
                     courses_data = file2.read()

            if len(courses_data) != 0:
                     print('Courses added:-')
                     print(courses_data)
            else:
                     print('File is empty. Please add a course first.')
        
        except FileNotFoundError:
            print("File isn't made yet. Please add a course first.")

     # METHOD FOR STUDENT TO CHOOSE A COURSE 
    def choose_courses(self,chosen_course,student_number):  
         
         ''' This method lets a registered student choose a course '''

         try:
              with open('courses_info.txt','r') as file:
                   lines = file.readlines()
              for line in lines:
                   if f"'name': '{chosen_course}'" in line:
                        self.student_courses[student_number] = chosen_course
                        with open('student_courses_info.txt','a') as file:
                                          file.write(str(self.student_courses) + '\n')
                        print('Course registered')
                        break
              else:
                    print('Course not in course list')
              
         except FileNotFoundError:
              print("The file that has the courses isn't made yet. Please add a course first.")

    # METHOD TO DISPLAY STUDENTS WITH THEIR COURSES   
    @staticmethod
    def  display_chosen_courses():

        ''' This method displays the courses chosen by each student '''

        try:
            with open("student_courses_info.txt", "r") as file3:
                student_courses_data = file3.read()

            if len(student_courses_data) != 0:
                print('Your courses registered:-')
                print(student_courses_data)

            else:
                print('File is empty. Please choose a course first.')
                 
        except FileNotFoundError:
            print("File isn't made yet. Please choose a course first.") 

    # METHOD TO REMOVE A COURSE FROM COURSE LIST
    def remove_course(self,course_name):   

            ''' This method removes a course from the file of courses and also removes data where a student has chosen removed course '''                                        

            found = False
             
            try:
                     with open('courses_info.txt','r') as file:
                            lines= file.readlines()

                     with open('courses_info.txt','w') as file:   # write mode to overwrite file
                            for line in lines:
                                   if f"'name': '{course_name}'" not in line:
                                          file.write(line)
                            else:
                                   found = True

                     if found == True:
                            print(f'{course_name} is deleted')
                     else:
                            print('course not found')

            except FileNotFoundError: 
                     print("File isn't made yet. Please add a course first.")

            if found == True:
                     try:
                         with open('student_courses_info.txt','r') as file:
                                   info = file.readlines()

                         with open('student_courses_info.txt','w') as file:
                                   for data in info:
                                          if f"'{course_name}'" not in data:
                                                 file.write(data)

                     except FileNotFoundError:       # This except just makes sure that python doesn't raise an error when try block fails
                            pass 

    # METHOD TO CHECK IF THE STUDENT IS REGISTERED
    def check_student_number(self,student_number):

       ''' This method just checks if a student is registered, then lets them choose a course if they are '''

       try:
            with open('student_info.txt','r') as file:
                 lines = file.readlines()
            for line in lines:
                 if f"'{student_number}'" in line:
                      print('This student is registered. Please select a course.')
                      chosen_course = input('Please select a course:')
                      self.choose_courses(chosen_course,student_number)           
                      break
            else:
                  print('Student name not found. Please register first')
       except FileNotFoundError:
            print("File isnt't made yet. Please create the file first.")

    # METHOD FOR A STUDENT TO UNREGISTER TO A COURSE
    def unselect_course(self,student_number):

        ''' This method lets a student unregister to a course, provided they have first registered in it '''

        unregistered_course = input('Enter the course name you want to unregister from: ') 
                  
        try:
              with open('student_courses_info.txt','r') as file:
                     lines= file.readlines()
                            
              for line in lines:
                     if f"'{student_number}': '{unregistered_course}'" in line :
                            print('Course unregistered')
                            with open('student_courses_info.txt','w') as file:
                                   for existing_line in lines:
                                          if f"'{student_number}': '{unregistered_course}'" not in existing_line: 
                                                 file.write(existing_line)
                     break

              else:
                     print("You can only unregister to a course you have registered in.")
                                                                                    
        except FileNotFoundError:
                             print("File isn't made yet. Please register a student to a course first.")

#########################################################################################################################################
class Instructor:

       """ This class stores instructor information and registers a course to a certain professor
       Attributes= fname: str, lname: str, prof_id: str, prof_email: str , professors: dict, professor_courses: dict
       Methods= verify_email(), verify_prof_id(), register_prof(), display_professors(), assign_course(), full_name(),
       display_assigned_courses(),remove_professor(), remove_assigned_courses() """

       # INITIALIZATION OF THE ATTRIBUTES 
       def __init__(self, fname=None, lname=None, prof_id=None, prof_email=None):

              ''' This method initializes the attributes of the class '''
              
              self.fname = fname
              self.lname = lname
              self.prof_id = prof_id
              self.prof_email = prof_email
              self.professors={}
              self.professor_courses={}

       # METHODS FOR VERIFICATION
       @staticmethod
       def verify_email(prof_email):

              ''' This method checks the validity of the email provided '''

              split_email = prof_email.split('@')

              if split_email[-1] == 'gmail.com':
                     return True
              else:
                     print('Cannot accept this email.')
                     return False

       @staticmethod
       def verify_prof_id(prof_id):

              ''' This method checks the validity of the ID number provided '''

              if prof_id[0:4] == 'PROF':
                     return True                              
              
              else: 
                     print('Cannot accept this ID number.')
                     return False

       # METHOD TO GENERATE FULL NAME
       def full_name(self,fname,lname):
              """ This method returns the full name """
              return f'{fname} {lname}'

       # METHOD TO ADD INSTRUCTOR INFO INTO A FILE
       def register_prof(self,fname,lname,prof_id,prof_email):
              """ This method adds data into a dict, adds dict to file """
              self.professors[prof_id]={
                     'name': self.full_name(fname,lname),
                     'email': prof_email
                                        }
              
              with open('professor_info.txt','a') as file:
                        file.write(str(self.professors) + '\n' )

       # METHOD TO DISPLAY STORED PROFESSOR INFO
       @staticmethod
       def display_professors():
              """ This method displays file professor_info.txt """
              try:
                     with open('professor_info.txt','r') as file:
                            professors_data = file.read()

                     if len(professors_data) != 0:
                            print('Professors registered:-')
                            print(professors_data)
                     else:
                            print('File is empty. Please register a professor first.')

              except FileNotFoundError:
                     print("File isn't made yet. Please register a professor first.")

       # METHOD TO ASSIGN A COURSE TO A PROFESSOR
       def assign_course(self,prof_name,course_name):
              """ This method lets a instructor choose a course to teach """
              try:
                     with open('professor_info.txt','r') as file:
                            lines = file.readlines()

                     for line in lines:

                            if f"'name': '{prof_name}'" in line:
                                   print('This professor is registered.')
                                   self.professor_courses[prof_name]= None    # Only storing professor name for now
                                   break
                     else:
                            print('Professor not found. Please register this professor first.')
                            return
                     
                     with open('courses_info.txt','r') as file2:
                             info = file2.readlines()
                     for line in info:
                            if f"'name': '{course_name}'" in line:
                                   print('Course found in list of courses.')
                                   self.professor_courses[prof_name]=course_name
                                   break
                     else:
                            print('Course not in list. Please add this course first.')
                            return
              
                     with open('professor_courses_info.txt','a') as file3:
                            file3.write(str(self.professor_courses) + '\n')
              except FileNotFoundError:
                     print("Files aren't made yet. Please register a professor and add a course first.") 

       # METHOD TO DISPLAY ALL PROFESSORS WHO TEACH A COURSE
       @staticmethod
       def display_assigned_courses():
              """ This method displays file professor_courses_info.txt """
              try:
                     with open('professor_courses_info.txt','r') as file:
                            prof_courses_data = file.read()

                     if len(prof_courses_data) != 0:
                            print('Courses assigned to professors:-')
                            print(prof_courses_data)
                     else:
                            print('File is empty. Please assign a course to a professor first.')

              except FileNotFoundError:
                     print('File not found. Please assign a course to a professor first.')

       # METHOD TO REMOVE A PROFESSOR
       def remove_professor(self,prof_name):
              """ This method removes professor from all files with that name """
              found = False
              try:
                     with open('professor_info.txt','r') as file:
                            lines = file.readlines()

                     with open('professor_info.txt','w') as file2:
                        for line in lines:
                            if f"'name': '{prof_name}'" not in line:
                                   file.write(line)
                        else:
                               found = True
                     if found == True:
                            print('Professor removed.')
                     else:
                            print('Professor not found')

              except FileNotFoundError:
                     print('File not found. Please register a professor first.')

              if found == True:
                     try:
                            with open('professor_courses_info.txt','r') as file:
                                   info = file.readlines()
              
                            with open('professor_courses_info.txt','w') as file2:
                                   for data in info:
                                          if f"'{prof_name}'" not in data:
                                                 file2.write(data)
                     except FileNotFoundError:
                            pass

       # METHOD TO REMOVE A PROFESSOR FROM TEACHING A COURSE
       def remove_assigned_courses(self,prof_name,course_name):
              """ This method unassigns a prof from a course """
              found = False
              try:
                     with open('Professor_courses_info.txt','r') as file:
                            lines = file.readlines()

                     with open('Professor_courses_info.txt','w') as file2:       
                         for line in lines:
                            if f"'{prof_name}': '{course_name}'" not in line:
                                   file2.write(line)
                            else:
                                   found= True
                     if found == True:
                            print('Assigned course with professor removed.')
                     else:
                            print('Professor and course not found.')

              except FileNotFoundError:
                     print("File isn't made yet. Please assign a course to a professor first.")

##########################################################################################################################################
class Enrollment:

       """This class checks the grades of a student and confirms if a student can graduate or not
       Attributes= full_name: str, course_name: str, grade: float, student_grades: dict 
       Methods= check_student_in_course(), register_student_with_grade(), display_register_student_with_grade(), 
       graduate_student(), check_student_passed()"""

       def __init__(self, full_name=None, course_name=None, grade=None):

              self.full_name = full_name
              self.course_name = course_name
              self.grade = grade 
              self.student_grades={}

       # METHOD TO CHECK IF STUDENT IN COURSE
       def check_student_in_course(self,student_id,chosen_course):
              """ This method checks if student in this course and registers them with other details """
              try:
                     with open('student_courses_info.txt','r') as file:
                            lines = file.readlines()
                     if len(lines) != 0:
                            for line in lines:
                                   if f"'{student_id}': '{chosen_course}'" in line:
                                          print('This student is registered in this course. please enter the following details.')
                                          percentage = float(input('Enter your marks in this course:'))
                                          full_name = input('Enter your full name:')
                                          print('Student registered in this course along with grade.')
                                          self.register_student_with_grade(full_name,chosen_course,percentage)
                                          break
                            else:
                                   print('This student is not in this course.')
                     else:
                            print('No student registered in any courses.')
              except FileNotFoundError:
                     print("File isn't made yet. please register a student to a course first") 
                                          
       # METHOD TO REGISTER A STUDENT WITH GRADE
       def register_student_with_grade(self,full_name,course_name,percentage):
              """ This method registers student """
              self.student_grades['name'] = full_name
              self.student_grades['course'] = course_name
              self.student_grades['percentage'] = percentage

              if percentage >= 95:
                      self.student_grades['grade'] = 'A+'

              elif percentage >= 90:                   
                     self.student_grades['grade'] = 'A'

              elif percentage >= 85:
                     self.student_grades['grade'] = 'B+'

              elif percentage >= 80:
                     self.student_grades['grade'] = 'B'

              elif percentage >= 75:
                     self.student_grades['grade'] = 'C+'

              elif percentage >= 70:
                     self.student_grades['grade'] = 'C'

              elif percentage >= 65:
                    self.student_grades['grade'] = 'D+'

              elif percentage >= 60:
                     self.student_grades['grade'] = 'D'
              else:
                     self.student_grades['grade'] = 'F'
                                                        
              with open('student_grades_info.txt','a') as file:
                     file.write(str(self.student_grades) + '\n')

       # METHOD TO DISPLAY STORED DATA
       @staticmethod
       def display_register_student_with_grade():
              """ This method displays the file """
              try:
                     with open('student_grades_info.txt','r') as file:
                            student_grades_data = file.read()
                     if len(student_grades_data) != 0:
                            print('Students registered with grades:-')
                            print(student_grades_data)
                     else:
                            print('File is empty. Please register a student with a grade first.')
              except FileNotFoundError:
                     print("File isn't made yet. Please register a student with a grade first.")

       # METHOD TO CHECK IF STUDENT PASSED IN A COURSE
       def check_student_passed(self,full_name):
              """ This method checks if student passed in file """
              try:
                     with open('student_grades_info.txt','r') as file:
                            lines = file.readlines()
                     for line in lines:
                            if f"'name': '{full_name}'" in line:
                                   print('This student is registered.')
                                   course_name = input('Enter the course you want to check if you passed in:')
                                   if f"'course': '{course_name}'" in line:
                                          print('This student is registered with this course')
                                          splitted_line = line.split("'grade': ")
                                          grade_part = splitted_line[-1].replace('}','').replace("'",'').strip()
                                          if grade_part in ['A+','A','B+','B','C+','C','D+','D']:
                                                 print('You passed in this course.')
                                          else:
                                                 print('You failed in this course.')
                                   else:
                                          print('Please register with this course first.')
                            break
                     else:
                            print('This student is not registered. Please register first.')
              except FileNotFoundError:
                     print("File isn't made yet. Please register a student with a marks first.")
       # METHOD TO GRADUATE A STUDENT
       def graduate_student(self,full_name):
              """ This method removes all data of this student if they passed """
              student_grade =[]
              try:
                     with open('student_grades_info.txt','r') as file:
                            lines = file.readlines()
                     for line in lines:
                            if f"'name': '{full_name}'" in line:
                                   splitted_line = line.split("'grade': ")
                                   grade_part = splitted_line[-1].replace('}','').replace("'",'').strip()
                                   student_grade.append(grade_part)
                     
                     if len(student_grade) == 0:
                            print('This student is not registered. Please register with grade first.')
                            return
                     else:
                            print('This student is registered')
                     

                     for grade in student_grade:
                            if grade  not in  ['A+','A','B+','B','C+','C','D+','D']:
                                   print('This student has failed in one or more courses. Cannot graduate.')
                                   return

                     remaining_students = []

                     for student in lines:
                            if f"'name': '{full_name}'" not in student:
                                   remaining_students.append(student)

                     with open('student_grades_info.txt','w') as file2:
                            for data in remaining_students:
                                   file2.write(data)
              except FileNotFoundError:
                     print("File isn't made yet. Please register a student with their marks first.")
                     return
              try:
                     with open('student_info.txt','r') as file:
                            lines = file.readlines()
                     for line in lines:
                            if f"'name': '{full_name}'" in line:
                                   split_line = line.split(':')
                                   student_number_part=split_line[0].replace('{','').replace("'",'').strip()
                                   break
                     with open('student_courses_info.txt','r') as file2:
                            data= file2.readlines()
                     with open('student_courses_info.txt','w') as file2:       
                         for info in data:
                            if f"'{student_number_part}'" not in info:
                                   file2.write(info)
              except FileNotFoundError:
                     print('Student courses information file not found.')
              try:
                     with open('student_info.txt','r') as file:
                            lines = file.readlines()  

                     with open('student_info.txt','w') as file2:
                            for line in lines:
                                   if f"'name': '{full_name}'" not in line:
                                          file2.write(line)
              except FileNotFoundError:
                     print('Student information file not found.')
              print(f'{full_name} has graduated and all records of this student have been removed.')