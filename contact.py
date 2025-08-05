import tkinter as tk
from tkinter import messagebox
import csv

# Function to save data to CSV
def save_to_csv():
    name = name_entry.get()
    email = email_entry.get()
    phone = phone_entry.get()
    address =address_entry.get()
    

    if not name or not email or not phone:
        messagebox.showwarning("Missing Info", "Please fill out all required fields.")
        return

    with open("contacts.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([name, email, phone, address, ])
    
    messagebox.showinfo("Success", "Contact saved successfully!")
    clear_fields()

# Function to clear the form
def clear_fields():
    name_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)
    

# GUI setup
root = tk.Tk()
root.title("Contact Form")
root.geometry("400x400")

tk.Label(root, text="Contact Us", font=("Helvetica", 20, "bold"), bg="#e6f2ff", fg="#004d99").pack(pady=20)



# Labels and entries
tk.Label(root, text="Name", bg="#e6f2ff", font=("Arial", 12)).pack()
name_entry = tk.Entry(root, width=30, font=("Arial", 12))
name_entry.pack(pady=5)

tk.Label(root, text="Email", bg="#e6f2ff", font=("Arial", 12)).pack()
email_entry = tk.Entry(root,  width=30, font=("Arial", 12))
email_entry.pack(pady=5)

tk.Label(root, text="Phone",  bg="#e6f2ff", font=("Arial", 12)).pack()
phone_entry = tk.Entry(root, width=30, font=("Arial", 12))
phone_entry.pack(pady=5)

tk.Label(root, text="Address", bg="#e6f2ff", font=("Arial", 12)).pack()
address_entry = tk.Entry(root, width=30, font=("Arial", 12))
address_entry.pack(pady=5)



tk.Button(root, text="Submit", command=save_to_csv).pack(pady=60)

root.mainloop()
