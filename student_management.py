class Course:
    def __init__(self, course_name):
        self.course_name = course_name

class Student:
    def __init__(self, name, roll, password):
        self.name = name
        self.roll = roll
        self.courses = []
        self.__password = password

    def enroll_course(self, course):
        self.courses.append(course.course_name)
        self.save_to_file()

    def save_to_file(self):
        with open("students.txt", "a") as file:
            file.write(f"Name: {self.name}, Roll: {self.roll}, Courses: {self.courses}\n\n")

    def get_password(self):
        return self.__password


def show_all_students():
    try:
        with open("students.txt", "r") as Myfile:
           content= Myfile.read()
        print(content)
    except Exception as error:
        print("No student data found yet.{error}")
