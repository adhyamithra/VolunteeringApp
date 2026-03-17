import tkinter as tk
from tkinter import messagebox, ttk
import mysql.connector

class VolunteeringApp:
    def __init__(self, root):
        self.root = root
        self.root.title("The Volunteering App")
        self.root.geometry("600x750")
        self.root.configure(bg='lightblue')

        # Connect to Database
        self.connect_database()

        # Build GUI
        self.create_widgets()

    def connect_database(self):
        try:
            # First connect without database to create it if it doesn't exist
            self.db = mysql.connector.connect(
                host='localhost',
                user='root',
                password='tiger123',
                auth_plugin='mysql_native_password'
            )
            self.cursor = self.db.cursor()
            self.init_database()
        except mysql.connector.Error as err:
            messagebox.showwarning(
                "Database Warning", 
                f"Could not connect to MySQL database at localhost with root/tiger123.\n\nError: {err}\n\nThe application will run in GUI-only mode for demonstration, but data will not be saved."
            )
            self.db = None
            self.cursor = None

    def init_database(self):
        # Create database and use it
        self.cursor.execute("CREATE DATABASE IF NOT EXISTS application")
        self.cursor.execute("USE application")
        
        # Predefined events and their descriptions
        self.events = {
            "park_cleaning": "Help us keep the city parks clean, green, and safe for everyone.",
            "beach_cleaning": "Join the coastal cleanup drive to protect marine life and keep our beaches pristine.",
            "save_nature": "Participate in tree planting drives and awareness campaigns to save nature.",
            "anti_bullying": "Stand up against bullying in schools and communities. Spread awareness and kindness.",
            "animal_shelter": "Spend time caring for rescue animals, walking dogs, and helping at the shelter.",
            "elderly_care": "Visit elderly care homes, spend time talking, playing games, and assisting them."
        }
        
        # Create tables for predefined events
        for event in self.events.keys():
            self.create_event_table(event)

        self.db.commit()

    def create_event_table(self, table_name):
        # Using parameterized query or safe string formatting
        # Make sure table_name only contains alphanumeric characters and underscores to prevent SQL injection
        safe_table_name = "".join(c for c in table_name if c.isalnum() or c == '_')
        if not safe_table_name:
            raise ValueError("Invalid table name")

        query = f"""
        CREATE TABLE IF NOT EXISTS {safe_table_name} (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(255),
            age INT,
            gender VARCHAR(50),
            dob VARCHAR(50),
            email VARCHAR(255),
            contactno VARCHAR(50)
        )
        """
        self.cursor.execute(query)

    def create_widgets(self):
        # Title Header
        title = tk.Label(self.root, text='THE VOLUNTEERING APP', fg='black', bg='lightblue', font=('Arial', 18, 'bold'))
        title.pack(pady=20)

        # Form Frame
        form_frame = tk.Frame(self.root, bg='lightblue')
        form_frame.pack(pady=5, fill='x', padx=50)

        # User Input Fields
        self.create_input_row(form_frame, 0, 'Name:')
        self.name_entry = tk.Entry(form_frame, width=40)
        self.name_entry.grid(row=0, column=1, pady=5)

        self.create_input_row(form_frame, 1, 'Age:')
        self.age_entry = tk.Entry(form_frame, width=40)
        self.age_entry.grid(row=1, column=1, pady=5)

        self.create_input_row(form_frame, 2, 'Gender:')
        self.gender_cb = ttk.Combobox(form_frame, values=["Male", "Female", "Other", "Prefer not to say"], width=38, state="readonly")
        self.gender_cb.grid(row=2, column=1, pady=5)

        self.create_input_row(form_frame, 3, 'Date of Birth (YYYY-MM-DD):')
        self.dob_entry = tk.Entry(form_frame, width=40)
        self.dob_entry.grid(row=3, column=1, pady=5)

        self.create_input_row(form_frame, 4, 'Email:')
        self.email_entry = tk.Entry(form_frame, width=40)
        self.email_entry.grid(row=4, column=1, pady=5)

        self.create_input_row(form_frame, 5, 'Contact No:')
        self.contact_entry = tk.Entry(form_frame, width=40)
        self.contact_entry.grid(row=5, column=1, pady=5)

        # Volunteering Options
        self.create_volunteering_options()

        # Submit Button
        submit_btn = tk.Button(self.root, text='Volunteer Now!', command=self.submit_form, width=20, bg='#4CAF50', fg='black', font=('Arial', 14, 'bold'))
        submit_btn.pack(pady=20)

    def create_input_row(self, parent, row, label_text):
        tk.Label(parent, text=label_text, bg='lightblue', anchor='w', font=('Arial', 10)).grid(row=row, column=0, sticky='w', pady=5, padx=(0, 10))

    def create_volunteering_options(self):
        options_frame = tk.LabelFrame(self.root, text="Select a Volunteering Program", bg='lightblue', font=('Arial', 12, 'bold'))
        options_frame.pack(pady=15, fill='x', padx=50)

        self.selected_event = tk.StringVar(value="park_cleaning")
        
        # Determine events dict based on whether db connected successfully or if we should use fallback
        events_to_display = getattr(self, 'events', {
            "park_cleaning": "Help us keep the city parks clean, green, and safe for everyone.",
            "beach_cleaning": "Join the coastal cleanup drive to protect marine life and keep our beaches pristine.",
            "save_nature": "Participate in tree planting drives and awareness campaigns to save nature.",
            "anti_bullying": "Stand up against bullying in schools and communities. Spread awareness and kindness.",
            "animal_shelter": "Spend time caring for rescue animals, walking dogs, and helping at the shelter.",
            "elderly_care": "Visit elderly care homes, spend time talking, playing games, and assisting them."
        })

        # Render radio buttons in a 2-column grid
        row = 0
        col = 0
        for event, desc in events_to_display.items():
            display_name = event.replace('_', ' ').title()
            rb = tk.Radiobutton(options_frame, text=display_name, variable=self.selected_event, value=event, bg='lightblue', command=self.update_event_details, font=('Arial', 10))
            rb.grid(row=row, column=col, sticky='w', padx=10, pady=5)
            col += 1
            if col > 1:
                col = 0
                row += 1

        # Custom Event Input
        custom_frame = tk.Frame(options_frame, bg='lightblue')
        custom_frame.grid(row=row, column=0, columnspan=2, sticky='w', padx=10, pady=10)
        self.custom_rb = tk.Radiobutton(custom_frame, text="Custom Program: ", variable=self.selected_event, value="custom", bg='lightblue', command=self.update_event_details, font=('Arial', 10))
        self.custom_rb.pack(side='left')
        self.custom_entry = tk.Entry(custom_frame, width=25)
        self.custom_entry.pack(side='left', padx=5)

        # Event Details Text Area
        details_frame = tk.LabelFrame(self.root, text="Event Details", bg='lightblue', font=('Arial', 12, 'bold'))
        details_frame.pack(pady=5, fill='x', padx=50)
        self.details_label = tk.Label(details_frame, text="", bg='white', wraplength=450, justify='left', font=('Arial', 10), height=3, relief="sunken")
        self.details_label.pack(pady=10, padx=10, fill='x')
        
        self.fallback_events = events_to_display # Keep it around for update_event_details
        self.update_event_details()  # Initialize text

    def update_event_details(self):
        event = self.selected_event.get()
        if event == "custom":
            self.details_label.config(text="Enter a custom volunteering program name in the text box above to register for it.")
        else:
            self.details_label.config(text=self.fallback_events.get(event, ""))

    def submit_form(self):
        name = self.name_entry.get().strip()
        age = self.age_entry.get().strip()
        gender = self.gender_cb.get().strip()
        dob = self.dob_entry.get().strip()
        email = self.email_entry.get().strip()
        contact = self.contact_entry.get().strip()
        event = self.selected_event.get()

        if event == "custom":
            event = self.custom_entry.get().strip().lower().replace(' ', '_')
            if not event:
                messagebox.showerror("Validation Error", "Please enter a custom program name.", parent=self.root)
                return
            # Allow only alphanumeric and underscores for table name
            event = "".join(e for e in event if e.isalnum() or e == '_')

        if not name or not age:
            messagebox.showerror("Validation Error", "Name and Age are required fields.", parent=self.root)
            return

        try:
            age = int(age)
        except ValueError:
            messagebox.showerror("Validation Error", "Age must be a valid number.", parent=self.root)
            return

        if not self.db:
            messagebox.showinfo(
                "Demo Mode - Success", 
                f"Data validated for {name} registering to {event.replace('_', ' ').title()}.\n\nNote: Database is not connected, so this information wasn't saved.",
                parent=self.root
            )
            self.clear_form()
            return

        # Backend Data Insertion
        try:
            # Ensure table exists (especially for new custom events)
            self.create_event_table(event)
            self.db.commit()

            # Insert data safely using parameterized queries
            query = f"INSERT INTO {event} (name, age, gender, dob, email, contactno) VALUES (%s, %s, %s, %s, %s, %s)"
            values = (name, age, gender, dob, email, contact)
            self.cursor.execute(query, values)
            self.db.commit()
            
            # Fetch and print to console (like the original code requested)
            self.cursor.execute(f"SELECT * FROM {event}")
            print(f'\n--- Entries (volunteers) for {event} ---')
            for row in self.cursor.fetchall():
                print(row)

            messagebox.showinfo("Success", f"Successfully registered {name} for {event.replace('_', ' ').title()}!", parent=self.root)
            self.clear_form()
            
        except Exception as e:
            messagebox.showerror("Database Error", f"Failed to insert data: {e}", parent=self.root)
            
    def clear_form(self):
        self.name_entry.delete(0, tk.END)
        self.age_entry.delete(0, tk.END)
        self.gender_cb.set('')
        self.dob_entry.delete(0, tk.END)
        self.email_entry.delete(0, tk.END)
        self.contact_entry.delete(0, tk.END)
        self.custom_entry.delete(0, tk.END)
        self.selected_event.set('park_cleaning')
        self.update_event_details()

if __name__ == "__main__":
    root = tk.Tk()
    app = VolunteeringApp(root)
    # Configure grid layout weighting to keep things centered if resizing
    root.columnconfigure(0, weight=1)
    root.rowconfigure(0, weight=1)
    root.mainloop()
