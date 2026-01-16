
from student_management import Student, Course, show_all_students


student1 = Student("Toriqul Islam", 1011, "Toriqul123")
student2 = Student("Saiful Islam", 1012, "Saiful123")
student3 = Student("shariful Islam", 1013, "Sharif123")

course1 = Course("Web Development with python, Django & React")
course2 = Course("Mobile App Development")
course3 = Course("SQL Database")

student1.enroll_course(course1)
student2.enroll_course(course2)
student3.enroll_course(course3)

print("All Students Data:\n")
show_all_students()

print("\nPassword :", student1.get_password())
print("\nPassword :", student2.get_password())
print("\nPassword :", student3.get_password())


