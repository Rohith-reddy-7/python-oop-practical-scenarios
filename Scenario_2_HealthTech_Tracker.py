
#SCENARIO 2: HEALTH TECH TRACKER
#Python OOP & Advanced Concepts (18 Topics)


from abc import ABC, abstractmethod
from queue import Queue
from threading import Thread, Lock
from multiprocessing import Process
from typing import final
import time


# 1. Introduction to OOP & Creating Objects

class Patient:
    def display(self):
        print("Patient Name: Rahul")
        print("Age: 25")
        print("Vitals: Normal")


patient1 = Patient()
patient1.display()

# Result / Output:
# Patient Name: Rahul
# Age: 25
# Vitals: Normal


# 2. Constructors & Object Initialization

class Patient:
    def __init__(self, name, age, vitals):
        self.name = name
        self.age = age
        self.vitals = vitals

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Vitals:", self.vitals)


patient1 = Patient("Rahul", 25, "Normal")
patient1.display()

# Result / Output:
# Name: Rahul
# Age: 25
# Vitals: Normal


# 3. Method Overloading
# Python does not support traditional method overloading by signature.
# Default arguments can provide similar behavior.

class Patient:
    def log_symptom(self, symptom, severity="Normal"):
        print("Symptom:", symptom)
        print("Severity:", severity)


patient1 = Patient()
patient1.log_symptom("Headache")
patient1.log_symptom("Fever", "High")

# Result / Output:
# Symptom: Headache
# Severity: Normal
# Symptom: Fever
# Severity: High


# 4. Static Members, Class-Level Attributes & Static Methods

class Patient:
    total_patients = 0

    def __init__(self, name):
        self.name = name
        Patient.total_patients += 1

    @staticmethod
    def hospital_message():
        print("Welcome to City Hospital")


patient1 = Patient("Rahul")
patient2 = Patient("Priya")
patient3 = Patient("Arun")

Patient.hospital_message()
print("Total Patients:", Patient.total_patients)

# Result / Output:
# Welcome to City Hospital
# Total Patients: 3


# 5. Access Specifiers, Getters & Setters

class Patient:
    def __init__(self, blood_pressure):
        self.__blood_pressure = blood_pressure

    def get_blood_pressure(self):
        return self.__blood_pressure

    def set_blood_pressure(self, new_value):
        if new_value > 0:
            self.__blood_pressure = new_value
        else:
            print("Invalid blood pressure")


patient1 = Patient(120)
print("Blood Pressure:", patient1.get_blood_pressure())

patient1.set_blood_pressure(130)
print("Updated Blood Pressure:", patient1.get_blood_pressure())

# Result / Output:
# Blood Pressure: 120
# Updated Blood Pressure: 130


# 6. Example Classes & Real-World Modelling

class Doctor:
    def __init__(self, name):
        self.name = name


class Appointment:
    def __init__(self, doctor, date):
        self.doctor = doctor
        self.date = date


class Patient:
    def __init__(self, name):
        self.name = name

    def book_appointment(self, appointment):
        print(self.name, "booked an appointment")
        print("Doctor:", appointment.doctor.name)
        print("Date:", appointment.date)


doctor1 = Doctor("Dr. Kumar")
appointment1 = Appointment(doctor1, "10 December")
patient1 = Patient("Rahul")

patient1.book_appointment(appointment1)

# Result / Output:
# Rahul booked an appointment
# Doctor: Dr. Kumar
# Date: 10 December


# 7. Inheritance & Types of Inheritance

class Doctor:
    def check_patient(self):
        print("Doctor checks patient")


class Cardiologist(Doctor):
    def treat_heart(self):
        print("Cardiologist treats heart diseases")


doctor1 = Cardiologist()
doctor1.check_patient()
doctor1.treat_heart()

# Result / Output:
# Doctor checks patient
# Cardiologist treats heart diseases


# 8. Method Overriding, super() and Final Keyword

class Doctor:
    def update_record(self):
        print("General patient record updated")

    @final
    def hospital_id(self):
        print("Hospital ID: H101")


class Cardiologist(Doctor):
    def update_record(self):
        super().update_record()
        print("Heart examination details added")


doctor1 = Cardiologist()
doctor1.update_record()
doctor1.hospital_id()

# Result / Output:
# General patient record updated
# Heart examination details added
# Hospital ID: H101


# 9. Polymorphism & Upcasting
# One function can work with different user types through a common method.

class HospitalUser:
    def notify(self):
        print("Hospital user received a notification")


class Doctor(HospitalUser):
    def notify(self):
        print("Doctor received an appointment notification")


class Patient(HospitalUser):
    def notify(self):
        print("Patient received an appointment reminder")


def schedule_appointment(user):
    user.notify()


doctor1 = Doctor()
patient1 = Patient()

schedule_appointment(doctor1)
schedule_appointment(patient1)

# Result / Output:
# Doctor received an appointment notification
# Patient received an appointment reminder


# 10. Abstraction & Interface Design
# Abstract classes define methods that subclasses must implement.

class HealthRecord(ABC):
    @abstractmethod
    def update_record(self):
        pass


class Patient(HealthRecord):
    def __init__(self, name):
        self.name = name

    def update_record(self):
        print("Health record updated for", self.name)


patient1 = Patient("Rahul")
patient1.update_record()

# Result / Output:
# Health record updated for Rahul


# 11. Capstone Integration – HealthTech Tracker
# Combine Patient, Doctor, and HealthRecord using a modular design.

class HealthRecord(ABC):
    @abstractmethod
    def update_record(self, details):
        pass


class Patient:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        self.record = None

    def attach_record(self, record):
        self.record = record

    def display(self):
        print("Patient:", self.name)
        print("Age:", self.age)


class Doctor:
    def __init__(self, name, specialization):
        self.name = name
        self.specialization = specialization

    def review_patient(self, patient):
        print(self.name, "is reviewing", patient.name)


class PatientHealthRecord(HealthRecord):
    def __init__(self):
        self.details = []

    def update_record(self, details):
        self.details.append(details)
        print("Record updated:", details)


patient1 = Patient("Rahul", 25)
doctor1 = Doctor("Dr. Kumar", "Cardiology")
record1 = PatientHealthRecord()

patient1.attach_record(record1)
patient1.display()
doctor1.review_patient(patient1)
patient1.record.update_record("Blood pressure: 120")

# Result / Output:
# Patient: Rahul
# Age: 25
# Dr. Kumar is reviewing Rahul
# Record updated: Blood pressure: 120


# 12. Introduction to Exception Handling: try-except-finally
# finally executes whether an exception occurs or not.

file_name = "vitals_log.txt"

try:
    with open(file_name, "w", encoding="utf-8") as file:
        file.write("Patient: Rahul | Heart Rate: 80\n")
        print("Vitals written to log file")
except OSError as error:
    print("File operation failed:", error)
finally:
    print("Vitals logging operation completed")

# Result / Output:
# Vitals written to log file
# Vitals logging operation completed


# 13. Types of Exceptions
# Demonstrate common Python exceptions and handle each one.

def demonstrate_exceptions():
    try:
        int("not-a-number")
    except ValueError:
        print("ValueError: Invalid number entered")

    try:
        values = [70, 80]
        print(values[5])
    except IndexError:
        print("IndexError: Patient data index does not exist")

    try:
        patient_data = None
        patient_data.get("heart_rate")
    except AttributeError:
        print("AttributeError: Patient data is not available")

    try:
        patient_data = {"name": "Rahul"}
        print(patient_data["blood_pressure"])
    except KeyError:
        print("KeyError: Blood pressure field is missing")


demonstrate_exceptions()

# Result / Output:
# ValueError: Invalid number entered
# IndexError: Patient data index does not exist
# AttributeError: Patient data is not available
# KeyError: Blood pressure field is missing


# 14. Custom Exception Classes
# Raise a domain-specific exception when a vital is outside the demo range.

class InvalidVitalException(Exception):
    pass


class Patient:
    def __init__(self, name, heart_rate):
        self.name = name
        self.heart_rate = heart_rate

    def check_vitals(self):
        if not 50 <= self.heart_rate <= 120:
            raise InvalidVitalException("Heart rate is outside the demo range")
        print("Vitals are within the configured demo range")


patient1 = Patient("Rahul", 80)
patient1.check_vitals()

patient2 = Patient("Arun", 140)
try:
    patient2.check_vitals()
except InvalidVitalException as error:
    print("Custom Error:", error)

# Result / Output:
# Vitals are within the configured demo range
# Custom Error: Heart rate is outside the demo range


# 15. Process vs Thread and Thread Lifecycle
# A thread runs a task within this process. start() begins it; join() waits for it.

def read_iot_service(service_name):
    print(service_name, "started")
    time.sleep(0.5)
    print(service_name, "finished reading data")


thread1 = Thread(target=read_iot_service, args=("Heart-rate service",))
thread2 = Thread(target=read_iot_service, args=("Temperature service",))

print("Main program started")
thread1.start()
thread2.start()

thread1.join()
thread2.join()
print("All IoT service threads completed")

# Result / Output (the order of the two service messages may vary):
# Main program started
# Heart-rate service started
# Temperature service started
# Heart-rate service finished reading data
# Temperature service finished reading data
# All IoT service threads completed


# 16. Multithreading vs Multiprocessing
# Threads are useful for I/O-bound monitoring; processes can run CPU-bound work
# separately. This small example demonstrates both approaches.

def send_realtime_alert():
    print("Thread: Checking real-time vitals and sending alerts")


def analyze_health_data():
    print("Process: Analyzing health data")


if __name__ == "__main__":
    alert_thread = Thread(target=send_realtime_alert)
    analysis_process = Process(target=analyze_health_data)

    alert_thread.start()
    analysis_process.start()

    alert_thread.join()
    analysis_process.join()

# Result / Output (thread/process message order may vary):
# Thread: Checking real-time vitals and sending alerts
# Process: Analyzing health data


# 17. Thread Synchronization & Race Conditions
# Lock ensures that only one thread updates the shared counter at a time.

class HealthMonitor:
    def __init__(self):
        self.completed_checks = 0
        self.lock = Lock()

    def complete_check(self):
        with self.lock:
            current_value = self.completed_checks
            time.sleep(0.01)
            self.completed_checks = current_value + 1


monitor = HealthMonitor()
threads = []

for _ in range(5):
    thread = Thread(target=monitor.complete_check)
    threads.append(thread)
    thread.start()

for thread in threads:
    thread.join()

print("Completed health checks:", monitor.completed_checks)

# Result / Output:
# Completed health checks: 5


# 18. Advantages of Multithreading & Capstone Integration
# Multiple monitors can add alerts to a shared queue safely. A lock protects
# shared state, while separate threads process monitoring tasks.

class HealthTechTracker:
    def __init__(self, heart_rate):
        self.heart_rate = heart_rate
        self.alert_queue = Queue()
        self.lock = Lock()

    def read_vitals(self):
        print("Reading patient vitals...")
        time.sleep(0.2)
        print("Heart rate:", self.heart_rate)

    def check_alerts(self, monitor_name):
        if self.heart_rate > 120 or self.heart_rate < 50:
            with self.lock:
                self.alert_queue.put(
                    f"{monitor_name}: Heart rate outside demo range"
                )
        else:
            with self.lock:
                self.alert_queue.put(
                    f"{monitor_name}: Vitals within demo range"
                )

    def display_alerts(self):
        while not self.alert_queue.empty():
            print("Alert:", self.alert_queue.get())


tracker = HealthTechTracker(80)

vitals_thread = Thread(target=tracker.read_vitals)
monitor_threads = [
    Thread(target=tracker.check_alerts, args=("Monitor 1",)),
    Thread(target=tracker.check_alerts, args=("Monitor 2",)),
]

vitals_thread.start()
for thread in monitor_threads:
    thread.start()

vitals_thread.join()
for thread in monitor_threads:
    thread.join()

tracker.display_alerts()

# Result / Output (the two monitor alerts may appear in either order):
# Reading patient vitals...
# Heart rate: 80
# Alert: Monitor 1: Vitals within demo range
# Alert: Monitor 2: Vitals within demo range

