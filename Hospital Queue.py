from datetime import datetime

# ==========================================================
# PATIENT CLASS
# ==========================================================
class Patient:

    token_counter = 1   # Manual token generator

    def __init__(self, name, age, problem, department, priority):

        self.name = name
        self.age = age
        self.problem = problem
        self.department = department
        self.priority = priority
        self.time = datetime.now()

        self.token = self.generate_token()

    def generate_token(self):
        token = "T" + str(Patient.token_counter)
        Patient.token_counter += 1
        return token

    def get_priority_value(self):
        if self.priority == "Emergency":
            return 1
        elif self.priority == "Senior":
            return 2
        else:
            return 3


# ==========================================================
# DOCTOR CLASS
# ==========================================================
class Doctor:

    def __init__(self, name, department, avg_time):

        self.name = name
        self.department = department
        self.avg_time = avg_time
        self.patients_handled = 0
        self.total_consult_time = 0

    def consult(self, patient):

        print("\n--------------------------------")
        print("Token", patient.token, "please proceed to Dr.", self.name)
        print("--------------------------------")

        self.patients_handled += 1
        self.total_consult_time += self.avg_time

        self.save_history(patient)

    def save_history(self, patient):

        file = open("patient_history.txt", "a")
        file.write(
            patient.token + " | " +
            patient.name + " | " +
            patient.problem + " | " +
            self.name + " | " +
            str(datetime.now()) + "\n"
        )
        file.close()

    def get_average_time(self):
        if self.patients_handled == 0:
            return 0
        return self.total_consult_time / self.patients_handled

    def get_status(self):
        if self.patients_handled == 0:
            return "Free"
        return "Busy"


# ==========================================================
# HOSPITAL CLASS
# ==========================================================
class Hospital:

    def __init__(self):

        self.departments = {
            "General": [],
            "Orthopedics": [],
            "Pediatrics": [],
            "Cardiology": []
        }

        self.valid_problems = {

    "General": [
        "Fever",
        "Common Cold",
        "Cough",
        "Flu",
        "Headache",
        "Migraine",
        "Gastritis",
        "Acidity",
        "Food Poisoning",
        "Diarrhea",
        "Typhoid",
        "Malaria",
        "Dengue",
        "Viral Infection",
        "Urinary Tract Infection",
        "Hypertension",
        "Diabetes",
        "Anemia",
        "Asthma"
    ],

    "Orthopedics": [
        "Fracture",
        "Dislocation",
        "Sprain",
        "Arthritis",
        "Osteoarthritis",
        "Rheumatoid Arthritis",
        "Back Pain",
        "Slip Disc",
        "Sciatica",
        "Knee Pain",
        "Shoulder Pain",
        "Ligament Tear",
        "Tendon Injury",
        "Osteoporosis",
        "Bone Infection",
        "Sports Injury"
    ],

    "Pediatrics": [
        "Neonatal Jaundice",
        "Measles",
        "Mumps",
        "Chickenpox",
        "Whooping Cough",
        "Pediatric Asthma",
        "Bronchiolitis",
        "Tonsillitis",
        "Ear Infection",
        "Growth Disorders",
        "Nutritional Deficiency",
        "Childhood Obesity",
        "ADHD",
        "Autism Spectrum Disorder",
        "Worm Infection",
        "Pediatric Fever"
    ],

    "Cardiology": [
        "Chest Pain",
        "Coronary Artery Disease",
        "Heart Attack",
        "Heart Failure",
        "Arrhythmia",
        "Bradycardia",
        "Tachycardia",
        "Hypertension",
        "Angina",
        "Cardiomyopathy",
        "Congenital Heart Disease",
        "Valve Disorders",
        "Atherosclerosis",
        "Peripheral Artery Disease"
    ]
} 

        self.doctors = [
            Doctor("Ravi", "General", 10),
            Doctor("Anita", "Orthopedics", 15),
            Doctor("Meena", "Pediatrics", 8),
            Doctor("Karthik", "Cardiology", 20)
        ]

        self.total_patients = 0
        self.emergency_cases = 0
        self.completed = []
        self.cancelled = []

    # ======================================================
    # MANUAL PRIORITY SORTING
    # ======================================================
    def sort_queue(self, department):

        queue = self.departments[department]

        # Simple Bubble Sort based on priority
        for i in range(len(queue)):
            for j in range(i + 1, len(queue)):
                if queue[i].get_priority_value() > queue[j].get_priority_value():
                    queue[i], queue[j] = queue[j], queue[i]

    # ======================================================
    # ADD PATIENT
    # ======================================================
    def add_patient(self):
        
        

        print("\n--- Patient Registration ---")

        name = input("Enter Name: ")
        try:
            age = int(input("Enter Age: "))
        except:
            print("Invalid Age...")
            return
        problem = input("Enter Problem: ").strip().title()

        # Flatten all problems into one list
        all_problems = []
        for dept in self.valid_problems:
            all_problems.extend(self.valid_problems[dept])

        if problem not in all_problems:
            print("Invalid Problem provided.")
            return

        
        department = input("Enter Department: ")
        priority = input("Enter Priority (Emergency/Senior/Normal): ")

        patient = Patient(name, age, problem, department, priority)

        self.departments[department].append(patient)
        self.sort_queue(department)

        self.total_patients += 1

        if priority == "Emergency":
            self.emergency_cases += 1

        print("\nSMS Sent: Appointment Confirmed")
        print("Your Token is:", patient.token)

        self.predict_wait_time(department)
        self.smart_suggestion()

    # ======================================================
    # WAITING TIME PREDICTION
    # ======================================================
    def predict_wait_time(self, department):

        doctor = self.get_doctor(department)
        queue_length = len(self.departments[department])
        wait_time = queue_length * doctor.avg_time

        print("Estimated Waiting Time:", wait_time, "minutes")

    # ======================================================
    # SMART SUGGESTION SYSTEM
    # ======================================================
    def smart_suggestion(self):

        least_busy_dept = None
        minimum = 999

        for dept in self.departments:
            if len(self.departments[dept]) < minimum:
                minimum = len(self.departments[dept])
                least_busy_dept = dept

        print("Suggestion: Least busy department is", least_busy_dept)

    # ======================================================
    # GET DOCTOR
    # ======================================================
    def get_doctor(self, department):

        for doctor in self.doctors:
            if doctor.department == department:
                return doctor

        return None

    # ======================================================
    # CALL NEXT PATIENT
    # ======================================================
    def call_next(self):

        department = input("Enter Department: ")

        if len(self.departments[department]) == 0:
            print("No patients waiting.")
            return

        patient = self.departments[department].pop(0)
        doctor = self.get_doctor(department)

        doctor.consult(patient)
        self.completed.append(patient)

    # ======================================================
    # CANCEL APPOINTMENT
    # ======================================================
    def cancel_appointment(self):

        token = input("Enter Token to cancel: ")

        for dept in self.departments:
            for patient in self.departments[dept]:
                if patient.token == token:
                    self.departments[dept].remove(patient)
                    self.cancelled.append(patient)
                    print("Appointment Cancelled")
                    return

        print("Token not found.")

    # ======================================================
    # RESCHEDULE
    # ======================================================
    def reschedule(self):

        token = input("Enter Token to reschedule: ")
        new_dept = input("Enter New Department: ")

        for dept in self.departments:
            for patient in self.departments[dept]:
                if patient.token == token:
                    self.departments[dept].remove(patient)
                    patient.department = new_dept
                    self.departments[new_dept].append(patient)
                    self.sort_queue(new_dept)
                    print("Appointment Rescheduled")
                    return

        print("Token not found.")

    # ======================================================
    # ADMIN MODE
    # ======================================================
    def admin_mode(self):

        password = input("Enter Admin Password: ")

        if password != "admin":
            print("Access Denied")
            return

        print("\n1. View Analytics")
        print("2. Add Doctor")
        print("3. Reset Queues")

        choice = input("Enter Choice: ")

        if choice == "1":
            self.analytics()

        elif choice == "2":
            name = input("Doctor Name: ")
            dept = input("Department: ")
            for doctor in self.doctors:
                if doctor.department == dept:
                    print("Doctor already Found...")
                    return
            avg = int(input("Average Consultation Time: "))

            new_doctor = Doctor(name, dept, avg)
            self.doctors.append(new_doctor)

            print("Doctor Added Successfully")

        elif choice == "3":
            for dept in self.departments:
                self.departments[dept] = []

            print("All Queues Reset")

    # ======================================================
    # ANALYTICS
    # ======================================================
    def analytics(self):

        print("\n----- DAILY REPORT -----")
        print("Total Patients:", self.total_patients)
        print("Emergency Cases:", self.emergency_cases)
        print("Completed:", len(self.completed))
        print("Cancelled:", len(self.cancelled))

        most_visited = None
        max_count = -1

        for doctor in self.doctors:

            print("\nDoctor:", doctor.name)
            print("Department:", doctor.department)
            print("Patients Handled:", doctor.patients_handled)
            print("Average Time:", doctor.get_average_time())
            print("Status:", doctor.get_status())

            if doctor.patients_handled > max_count:
                max_count = doctor.patients_handled
                most_visited = doctor.name

        print("\nMost Visited Doctor:", most_visited)

    # ======================================================
    # GENERATE DAILY REPORT FILE
    # ======================================================
    def generate_report(self):

        file = open("daily_report.txt", "w")

        file.write("SMART HOSPITAL DAILY REPORT\n")
        file.write("Date: " + str(datetime.now()) + "\n")
        file.write("Total Patients: " + str(self.total_patients) + "\n")
        file.write("Emergency Cases: " + str(self.emergency_cases) + "\n")
        file.write("Completed: " + str(len(self.completed)) + "\n")
        file.write("Cancelled: " + str(len(self.cancelled)) + "\n")

        file.close()

        print("Daily Report Generated Successfully.")


# ==========================================================
# MAIN PROGRAM
# ==========================================================

def main_menu():
    while True:
        print("\n====== SMART HOSPITAL SYSTEM ======")
        print("1. Register Patient")
        print("2. Call Next Patient")
        print("3. Cancel Appointment")
        print("4. Reschedule Appointment")
        print("5. Admin Mode")
        print("6. Generate Daily Report")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            hospital.add_patient()

        elif choice == "2":
            hospital.call_next()

        elif choice == "3":
            hospital.cancel_appointment()

        elif choice == "4":
            hospital.reschedule()

        elif choice == "5":
            hospital.admin_mode()

        elif choice == "6":
            hospital.generate_report()

        elif choice == "7":
            print("System Closed")

        else:
            print("Invalid Choice")



hospital = Hospital()
main_menu()