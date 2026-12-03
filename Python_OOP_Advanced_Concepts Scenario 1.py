# SCENARIO 1: SMARTLMS

# 1. Introduction to OOP & Creating Objects

class Course:
    def display(self):
        print("Course Name: Python Programming")
        print("Course Code: PY101")
        print("Duration: 3 Months")


course1 = Course()
course1.display()

# Result / Output:
# Course Name: Python Programming
# Course Code: PY101
# Duration: 3 Months


# 2. Constructors & Object Initialization

class Course:
    def __init__(self, course_name, course_code, duration="3 Months"):
        self.course_name = course_name
        self.course_code = course_code
        self.duration = duration

    def display(self):
        print("Course Name:", self.course_name)
        print("Course Code:", self.course_code)
        print("Duration:", self.duration)

    @classmethod
    def copy_course(cls, course):
        return cls(course.course_name, course.course_code, course.duration)


course1 = Course("Python Programming", "PY101")
course2 = Course.copy_course(course1)

course1.display()
course2.display()

# Result / Output:
# Course Name: Python Programming
# Course Code: PY101
# Duration: 3 Months
# Course Name: Python Programming
# Course Code: PY101
# Duration: 3 Months


# 3. Method Overloading
# Python does not support traditional method overloading by signature.
# Default arguments can provide similar behavior.

class Course:
    def upload_material(self, material_name, content_type="PDF"):
        print("Material:", material_name)
        print("Content Type:", content_type)


course1 = Course()
course1.upload_material("Python Notes")
course1.upload_material("Python Tutorial", "Video")

# Result / Output:
# Material: Python Notes
# Content Type: PDF
# Material: Python Tutorial
# Content Type: Video


# 4. Static Members, Class-Level Attributes & Static Methods

class Course:
    total_courses = 0

    def __init__(self, course_name):
        self.course_name = course_name
        Course.total_courses += 1

    @staticmethod
    def platform_message():
        print("Welcome to SmartLMS")


course1 = Course("Python Programming")
course2 = Course("Data Structures")
course3 = Course("Database Management")

Course.platform_message()
print("Total Courses:", Course.total_courses)

# Result / Output:
# Welcome to SmartLMS
# Total Courses: 3


# 5. Access Specifiers, Getters & Setters

class Course:
    def __init__(self, course_id):
        self.__course_id = course_id

    def get_course_id(self):
        return self.__course_id

    def set_course_id(self, new_course_id):
        if new_course_id:
            self.__course_id = new_course_id
        else:
            print("Invalid Course ID")


course1 = Course("PY101")
print("Course ID:", course1.get_course_id())

course1.set_course_id("PY102")
print("Updated Course ID:", course1.get_course_id())

# Result / Output:
# Course ID: PY101
# Updated Course ID: PY102


# 6. Example Classes & Real-World Modelling
# Composition: a Student enrolls in a Course, and a Course has an Instructor.

class Instructor:
    def __init__(self, name):
        self.name = name


class Course:
    def __init__(self, course_name, instructor):
        self.course_name = course_name
        self.instructor = instructor


class Student:
    def __init__(self, name):
        self.name = name

    def enroll(self, course):
        print(self.name, "enrolled in", course.course_name)
        print("Instructor:", course.instructor.name)


instructor1 = Instructor("Dr. Kumar")
course1 = Course("Python Programming", instructor1)
student1 = Student("Rahul")

student1.enroll(course1)

# Result / Output:
# Rahul enrolled in Python Programming
# Instructor: Dr. Kumar


# 7. Inheritance & Types of Inheritance

class User:
    def login(self):
        print("User logged in")


class Student(User):
    def access_course(self):
        print("Student accessed the course")


class TeachingAssistant(Student):
    def assist_students(self):
        print("Teaching Assistant is helping students")


ta = TeachingAssistant()
ta.login()
ta.access_course()
ta.assist_students()

# Result / Output:
# User logged in
# Student accessed the course
# Teaching Assistant is helping students


# 8. Method Overriding, super() and Final Keyword

from typing import final


class User:
    def display_role(self):
        print("General user")

    @final
    def platform_name(self):
        print("Platform: SmartLMS")


class Student(User):
    def display_role(self):
        super().display_role()
        print("Role: Student")


student1 = Student()
student1.display_role()
student1.platform_name()

# Result / Output:
# General user
# Role: Student
# Platform: SmartLMS


# 9. Polymorphism & Upcasting
# One function works with different user types through a common method.

class User:
    def notify(self):
        print("User received a notification")


class Student(User):
    def notify(self):
        print("Student received a course notification")


class Instructor(User):
    def notify(self):
        print("Instructor received a teaching notification")


def notify_user(user):
    user.notify()


student1 = Student()
instructor1 = Instructor()

notify_user(student1)
notify_user(instructor1)

# Result / Output:
# Student received a course notification
# Instructor received a teaching notification


# 10. Abstraction & Interface Design
# Abstract classes define methods that subclasses must implement.

from abc import ABC, abstractmethod


class User(ABC):
    @abstractmethod
    def login(self):
        pass

    @abstractmethod
    def logout(self):
        pass


class Student(User):
    def login(self):
        print("Student logged in")

    def logout(self):
        print("Student logged out")


class Instructor(User):
    def login(self):
        print("Instructor logged in")

    def logout(self):
        print("Instructor logged out")


student1 = Student()
instructor1 = Instructor()

student1.login()
student1.logout()
instructor1.login()
instructor1.logout()

# Result / Output:
# Student logged in
# Student logged out
# Instructor logged in
# Instructor logged out


# 11. Capstone Integration – SmartLMS
# Combine User, Student, Instructor, and Course into a modular design.

from abc import ABC, abstractmethod


class User(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def dashboard(self):
        pass


class Student(User):
    def dashboard(self):
        print("Student Dashboard:", self.name)


class Instructor(User):
    def dashboard(self):
        print("Instructor Dashboard:", self.name)


class Course:
    def __init__(self, course_name, instructor):
        self.course_name = course_name
        self.instructor = instructor
        self.students = []

    def enroll_student(self, student):
        self.students.append(student)
        print(student.name, "enrolled in", self.course_name)

    def display_course(self):
        print("Course:", self.course_name)
        print("Instructor:", self.instructor.name)
        print("Enrolled Students:", len(self.students))


student1 = Student("Rahul")
instructor1 = Instructor("Dr. Kumar")
course1 = Course("Python Programming", instructor1)

student1.dashboard()
instructor1.dashboard()
course1.enroll_student(student1)
course1.display_course()

# Result / Output:
# Student Dashboard: Rahul
# Instructor Dashboard: Dr. Kumar
# Rahul enrolled in Python Programming
# Course: Python Programming
# Instructor: Dr. Kumar
# Enrolled Students: 1


# 12. Introduction to Exception Handling: try-except-finally
# Handle errors that may occur while reading course material from a file.

file_name = "course_material.txt"

try:
    with open(file_name, "r", encoding="utf-8") as file:
        material = file.read()
        print("Course Material:", material)
except FileNotFoundError:
    print("Error: Course material file not found")
except OSError as error:
    print("File operation failed:", error)
finally:
    print("Course material loading operation completed")

# Result / Output (if course_material.txt does not exist):
# Error: Course material file not found
# Course material loading operation completed


# 13. Types of Exceptions
# Demonstrate common Python exceptions and handle each one.

def demonstrate_exceptions():
    try:
        int("Python")
    except ValueError:
        print("ValueError: Invalid value entered")

    try:
        courses = ["Python", "Java"]
        print(courses[5])
    except IndexError:
        print("IndexError: Course index does not exist")

    try:
        user = None
        user.login()
    except AttributeError:
        print("AttributeError: User object is not available")

    try:
        course_data = {"name": "Python"}
        print(course_data["duration"])
    except KeyError:
        print("KeyError: Course duration is missing")


demonstrate_exceptions()

# Result / Output:
# ValueError: Invalid value entered
# IndexError: Course index does not exist
# AttributeError: User object is not available
# KeyError: Course duration is missing


# 14. Custom Exception Classes
# Raise a domain-specific exception when a student exceeds the enrollment limit.

class CourseLimitExceededError(Exception):
    pass


class Course:
    def __init__(self, course_name, max_students):
        self.course_name = course_name
        self.max_students = max_students
        self.students = []

    def enroll_student(self, student_name):
        if len(self.students) >= self.max_students:
            raise CourseLimitExceededError(
                "Maximum course enrollment limit reached"
            )

        self.students.append(student_name)
        print(student_name, "enrolled successfully")


course1 = Course("Python Programming", 2)

course1.enroll_student("Rahul")
course1.enroll_student("Priya")

try:
    course1.enroll_student("Arun")
except CourseLimitExceededError as error:
    print("Custom Error:", error)

# Result / Output:
# Rahul enrolled successfully
# Priya enrolled successfully
# Custom Error: Maximum course enrollment limit reached


# 15. Process vs Thread and Thread Lifecycle
# start() begins thread execution; join() waits for the thread to finish.

import threading
import time


def send_notification(student_name):
    print("Notification started for", student_name)
    time.sleep(0.5)
    print("Notification sent to", student_name)


thread1 = threading.Thread(target=send_notification, args=("Rahul",))
thread2 = threading.Thread(target=send_notification, args=("Priya",))

print("Main program started")
thread1.start()
thread2.start()

thread1.join()
thread2.join()

print("All notification threads completed")

# Result / Output (the order of the two notification messages may vary):
# Main program started
# Notification started for Rahul
# Notification started for Priya
# Notification sent to Rahul
# Notification sent to Priya
# All notification threads completed


# 16. Multithreading vs Multiprocessing
# Threads are suitable for I/O-bound notification work.
# Processes can be used for CPU-bound content analytics.

from multiprocessing import Process
from threading import Thread


def send_alert():
    print("Thread: Sending LMS notification")


def analyze_course_content():
    print("Process: Analyzing course content")


if __name__ == "__main__":
    notification_thread = Thread(target=send_alert)
    analytics_process = Process(target=analyze_course_content)

    notification_thread.start()
    analytics_process.start()

    notification_thread.join()
    analytics_process.join()

# Result / Output (thread/process message order may vary):
# Thread: Sending LMS notification
# Process: Analyzing course content


# 17. Thread Synchronization & Race Conditions
# Lock protects shared progress data when multiple threads update it.

import threading
import time


class CourseProgress:
    def __init__(self):
        self.completed_modules = 0
        self.lock = threading.Lock()

    def complete_module(self):
        with self.lock:
            current_value = self.completed_modules
            time.sleep(0.01)
            self.completed_modules = current_value + 1


progress = CourseProgress()
threads = []

for _ in range(5):
    thread = threading.Thread(target=progress.complete_module)
    threads.append(thread)
    thread.start()

for thread in threads:
    thread.join()

print("Completed Modules:", progress.completed_modules)

# Result / Output:
# Completed Modules: 5


# 18. Advantages of Multithreading & Capstone Integration
# Multiple threads can handle notifications and progress updates concurrently.
# A lock protects shared progress data from race conditions.

import threading
import time


class SmartLMS:
    def __init__(self):
        self.completed_modules = 0
        self.notifications = []
        self.lock = threading.Lock()

    def update_progress(self, student_name):
        with self.lock:
            self.completed_modules += 1
            print(
                student_name,
                "completed a module. Total:",
                self.completed_modules
            )

    def send_notification(self, student_name):
        time.sleep(0.1)
        with self.lock:
            self.notifications.append(
                "Notification sent to " + student_name
            )
            print(self.notifications[-1])


lms = SmartLMS()

threads = [
    threading.Thread(target=lms.update_progress, args=("Rahul",)),
    threading.Thread(target=lms.update_progress, args=("Priya",)),
    threading.Thread(target=lms.send_notification, args=("Rahul",)),
    threading.Thread(target=lms.send_notification, args=("Priya",)),
]

for thread in threads:
    thread.start()

for thread in threads:
    thread.join()

print("Final Completed Modules:", lms.completed_modules)

# Result / Output (thread message order may vary):
# Rahul completed a module. Total: 1
# Priya completed a module. Total: 2
# Notification sent to Rahul
# Notification sent to Priya
# Final Completed Modules: 2
