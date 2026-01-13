class Patient:
    def __init__(self, name, age):
        self.name = name
        self.age = age







class Doctor:
    def __init__(self, name, specialty):
        self.name = name
        self.specialty = specialty







class Appointment:
    def __init__(self, date, patient, doctor):
        self.date = date
        self.patient = patient
        self.doctor = doctor
    def show_appointment(self):
        print(f"Sana: {self.date}")
        print(f"Bemor: {self.patient.name}, {self.patient.age} yosh")
        print(f"Shifokor: {self.doctor.name}, {self.doctor.specialty}")
        print()


patient1 = Patient("Laylo", 34)
patient2 = Patient("abu", 98)
doctor1 = Doctor("Toxir. Toxirov", "Kardiolog")
doctor2 = Doctor("Dr. Ali", "Nevrolog")
appointment1 = Appointment("2026-01-13", patient1, doctor1)
appointment2 = Appointment("2026-01-12", patient2, doctor2)
appointment1.show_appointment()
appointment2.show_appointment()