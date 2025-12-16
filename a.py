import graphviz
from graphviz import Digraph

# Create ER diagram using Graphviz
dot = Digraph(comment="Hospital Management System ER Diagram")

# Entities
dot.node("Patient", "Patient\n(Patient_ID, Name, Age, Gender, Contact, Address, Medical_History)")
dot.node("Doctor", "Doctor\n(Doctor_ID, Name, Specialization, Contact, Schedule)")
dot.node("Appointment", "Appointment\n(Appointment_ID, Date, Time, Status)")
dot.node("Prescription", "Prescription\n(Prescription_ID, Medicines, Dosage, Date)")
dot.node("Bill", "Bill\n(Bill_ID, Amount, Date, Payment_Status)")

# Relationships
dot.edge("Patient", "Appointment", label="books")
dot.edge("Doctor", "Appointment", label="manages")
dot.edge("Doctor", "Prescription", label="gives")
dot.edge("Patient", "Prescription", label="receives")
dot.edge("Patient", "Bill", label="pays")
dot.edge("Appointment", "Prescription", label="linked to")

# Save and render as PNG
file_path = "/mnt/data/hms_er_diagram"
dot.render(file_path, format="png", cleanup=True)

print(file_path + ".png")
