import tkinter as tk
from tkinter import messagebox, ttk
import datetime

# Patient class
class Patient:
    def __init__(self, patient_id, name, age, gender, disease, contact):
        self.patient_id = patient_id
        self.name = name
        self.age = age
        self.gender = gender
        self.disease = disease
        self.contact = contact
        self.admission_date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    def to_tuple(self):
        return (self.patient_id, self.name, self.age, self.gender, self.disease, self.contact, self.admission_date)

# Hospital Management System class
class HospitalManagementSystem:
    def __init__(self, master):
        self.master = master
        master.title("🏥 Hospital Management System")
        master.geometry("900x600")
        master.config(bg="#f0f3f7")

        self.patients = {}
        self.patient_count = 0

        # Title
        tk.Label(master, text="🏥 Hospital Management System", font=("Helvetica", 24, "bold"), bg="#f0f3f7", fg="#0077cc").pack(pady=20)

        # Buttons Frame
        frame_buttons = tk.Frame(master, bg="#f0f3f7")
        frame_buttons.pack(pady=10)
        style = ttk.Style()
        style.configure("TButton", font=("Arial", 12), padding=6)

        ttk.Button(frame_buttons, text="Add Patient ➕", command=self.add_patient).grid(row=0, column=0, padx=10)
        ttk.Button(frame_buttons, text="Update Patient ✏️", command=self.update_patient).grid(row=0, column=1, padx=10)
        ttk.Button(frame_buttons, text="Delete Patient 🗑️", command=self.delete_patient).grid(row=0, column=2, padx=10)
        ttk.Button(frame_buttons, text="Search Patient 🔍", command=self.search_patient).grid(row=0, column=3, padx=10)
        ttk.Button(frame_buttons, text="View All Patients 📜", command=self.view_patients).grid(row=0, column=4, padx=10)
        ttk.Button(frame_buttons, text="Exit ❌", command=master.quit).grid(row=0, column=5, padx=10)

        # Patient Table
        columns = ("ID", "Name", "Age", "Gender", "Disease", "Contact", "Admission Date")
        self.tree = ttk.Treeview(master, columns=columns, show="headings", height=20)
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=120 if col != "Disease" else 150)
        self.tree.pack(pady=20)

    # Functions
    def add_patient(self):
        popup = tk.Toplevel(self.master)
        popup.title("Add Patient")
        popup.geometry("400x400")
        popup.config(bg="#e0f7fa")

        tk.Label(popup, text="Add New Patient", font=("Arial", 16, "bold"), bg="#e0f7fa").pack(pady=10)

        labels = ["Name", "Age", "Gender", "Disease", "Contact"]
        entries = {}

        for label in labels:
            tk.Label(popup, text=label, font=("Arial", 12), bg="#e0f7fa").pack(pady=5)
            entry = tk.Entry(popup, font=("Arial", 12))
            entry.pack()
            entries[label] = entry

        def save():
            name = entries["Name"].get()
            age = entries["Age"].get()
            gender = entries["Gender"].get()
            disease = entries["Disease"].get()
            contact = entries["Contact"].get()

            if not name or not age or not gender or not disease or not contact:
                messagebox.showerror("Error", "All fields are required!")
                return

            self.patient_count += 1
            patient = Patient(self.patient_count, name, age, gender, disease, contact)
            self.patients[self.patient_count] = patient
            self.tree.insert("", tk.END, values=patient.to_tuple())
            messagebox.showinfo("Success", f"Patient {name} added successfully!")
            popup.destroy()

        ttk.Button(popup, text="Save", command=save).pack(pady=20)

    def update_patient(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showerror("Error", "Select a patient to update!")
            return
        patient_id = int(self.tree.item(selected_item)["values"][0])
        patient = self.patients[patient_id]

        popup = tk.Toplevel(self.master)
        popup.title("Update Patient")
        popup.geometry("400x400")
        popup.config(bg="#fff3e0")

        tk.Label(popup, text=f"Update Patient ID {patient_id}", font=("Arial", 16, "bold"), bg="#fff3e0").pack(pady=10)

        labels = ["Name", "Age", "Gender", "Disease", "Contact"]
        entries = {}

        for label in labels:
            tk.Label(popup, text=label, font=("Arial", 12), bg="#fff3e0").pack(pady=5)
            entry = tk.Entry(popup, font=("Arial", 12))
            entry.pack()
            entry.insert(0, getattr(patient, label.lower()))
            entries[label] = entry

        def save():
            patient.name = entries["Name"].get()
            patient.age = entries["Age"].get()
            patient.gender = entries["Gender"].get()
            patient.disease = entries["Disease"].get()
            patient.contact = entries["Contact"].get()
            self.view_patients()
            messagebox.showinfo("Success", f"Patient ID {patient_id} updated successfully!")
            popup.destroy()

        ttk.Button(popup, text="Update", command=save).pack(pady=20)

    def delete_patient(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showerror("Error", "Select a patient to delete!")
            return
        patient_id = int(self.tree.item(selected_item)["values"][0])
        confirm = messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete Patient ID {patient_id}?")
        if confirm:
            del self.patients[patient_id]
            self.view_patients()
            messagebox.showinfo("Deleted", f"Patient ID {patient_id} deleted successfully!")

    def search_patient(self):
        keyword = tk.simpledialog.askstring("Search Patient", "Enter Name or Disease:").lower()
        if not keyword:
            return
        self.tree.delete(*self.tree.get_children())
        found = False
        for patient in self.patients.values():
            if keyword in patient.name.lower() or keyword in patient.disease.lower():
                self.tree.insert("", tk.END, values=patient.to_tuple())
                found = True
        if not found:
            messagebox.showinfo("Not Found", "No matching records found!")

    def view_patients(self):
        self.tree.delete(*self.tree.get_children())
        for patient in self.patients.values():
            self.tree.insert("", tk.END, values=patient.to_tuple())

# Run the app
root = tk.Tk()
app = HospitalManagementSystem(root)
root.mainloop()
