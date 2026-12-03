class Student:
    def __init__(self, roll_number, name, email):
        self.__roll_number = roll_number
        self.__name = name
        self.__email = email

    def get_roll_number(self):
        return self.__roll_number

    def get_name(self):
        return self.__name

    def get_email(self):
        return self.__email

    def display_details(self):
        print(f"Roll Number: {self.__roll_number}")
        print(f"Name: {self.__name}")
        print(f"Email: {self.__email}")


class UGStudent(Student):
    def __init__(self, roll_number, name, email, course):
        super().__init__(roll_number, name, email)
        self.course = course

    def display_details(self):
        print("\n--- Undergraduate Student ---")
        super().display_details()
        print(f"Course: {self.course}")


class Course:
    def __init__(self, course_id, course_name):
        self.course_id = course_id
        self.course_name = course_name

    def display_course(self):
        print(f"Course ID: {self.course_id}")
        print(f"Course Name: {self.course_name}")
