from datetime import datetime
class patient():
    def __init__(self,id,nm,age):
        self.patient_name = nm 
        self.patientID = id
        self.set_age(age) 
        self.admission_date = datetime.today()
        
    def display(self):
        print(f"{self.patient_name}")
        print(f"{self.patientID}")
        print(f"{self.age}")
        print(f"{self.admission_date}")
    def set_age(self,age):
        self.age = age
        
id = int(input("Enter patient ID :"))
nm = int(input("Enter patient Name :"))


age = int(input("Enter patient age :"))


