"""
RescueNet GUI
----------------
Modern Tkinter-based GUI for:
- Secure login (hashed password stored locally)
- Symptom input with medicine recommendations
- Nearby medical shops and doctors with click-to-view contact
- Appointment booking with confirmation popup
"""

import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import re, time, json, hashlib, os, threading

# -------------------------
# Simple credential handling
# -------------------------
CRED_FILE = "user_creds.json"


def hash_password(password: str, salt: str) -> str:
    return hashlib.sha256((salt + password).encode("utf-8")).hexdigest()


def load_credentials():
    if not os.path.exists(CRED_FILE):
        return None
    try:
        with open(CRED_FILE, "r") as f:
            return json.load(f)
    except Exception:
        return None


def save_credentials(username: str, password: str):
    salt = hashlib.sha256(os.urandom(32)).hexdigest()[:16]
    creds = {"username": username, "salt": salt, "hash": hash_password(password, salt)}
    with open(CRED_FILE, "w") as f:
        json.dump(creds, f)


def check_credentials(password: str) -> bool:
    creds = load_credentials()
    if not creds:
        return False
    return creds.get("hash") == hash_password(password, creds.get("salt", ""))


# -------------------------
# Medical assistance core logic
# -------------------------
RECOMMENDATIONS = {
    "fever": "Paracetamol, Ibuprofen",
    "headache": "Aspirin, Ibuprofen, Paracetamol",
    "cold": "Decongestants, cough syrup",
    "stomach_ache": "Antacids",
    "sore_throat": "Lozenges",
}

PLACES = {
    "medical shops": [
        {"name": "City Pharmacy", "number": "+91-12345-67890"},
        {"name": "Wellness Mart", "number": "+91-12345-67891"},
        {"name": "Health First", "number": "+91-12345-67892"},
    ],
    "doctors": [
        {"name": "Dr. Siraj Mehta (General Physician)", "number": "+91-12345-67893"},
        {"name": "Dr. Manish Padekar (Pediatrician)", "number": "+91-12345-67894"},
        {"name": "Dr. Karan Mishra (Internal Medicine)", "number": "+91-12345-67895"},
    ],
}


def parse_symptoms(text: str):
    return [t.strip() for t in re.split(r"[\,\s]+", text.strip()) if t.strip()]


def get_medicine_recommendations(symptoms):
    found = []
    for s in symptoms:
        key = s.lower().replace(" ", "_")
        if key in RECOMMENDATIONS:
            found.append((s, RECOMMENDATIONS[key]))
    return found


# -------------------------
# GUI Class
# -------------------------
class RescueNetApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Rescue Net — Medical Assistance")
        self.geometry("850x550")
        self.configure(bg="#e9ecef")

        # Modern style
        self.style = ttk.Style(self)
        if "vista" in self.style.theme_names():
            self.style.theme_use("vista")
        elif "clam" in self.style.theme_names():
            self.style.theme_use("clam")
        else:
            self.style.theme_use("default")

        # Global Styles
        self.style.configure("Header.TLabel",
                             font=("Segoe UI", 20, "bold"),
                             foreground="#1976d2",
                             background="#e9ecef")
        self.style.configure("Sub.TLabel",
                             font=("Segoe UI", 11),
                             background="#e9ecef")
        self.style.configure("Card.TFrame",
                             background="white",
                             relief="groove",
                             borderwidth=2)

        # Accent Button style with visible hover
        self.style.configure("Accent.TButton",
                             font=("Segoe UI", 10, "bold"),
                             foreground="Black",
                             background="#1976d2",
                             padding=6)
        self.style.map("Accent.TButton",
                       background=[("active", "#1259a7"), ("disabled", "#8E1717")],
                       foreground=[("disabled", "#ac2121")])

        self.container = ttk.Frame(self, padding=15, style="Card.TFrame")
        self.container.pack(fill="both", expand=True, padx=15, pady=15)

        if load_credentials() is None:
            self.show_setup()
        else:
            self.show_login()

    # -----------------
    # Setup & Login
    # -----------------
    def clear_container(self):
        for child in self.container.winfo_children():
            child.destroy()

    def show_setup(self):
        self.clear_container()

        ttk.Label(self.container, text="Welcome to Rescue Net", style="Header.TLabel").pack(anchor="center", pady=10)
        ttk.Label(self.container, text="Create your account to get started.", style="Sub.TLabel").pack(anchor="center", pady=5)

        card = ttk.Frame(self.container, style="Card.TFrame", padding=15)
        card.pack(pady=20, ipadx=5, ipady=5)

        ttk.Label(card, text="Username:").grid(row=0, column=0, sticky="w", pady=5)
        self.setup_user = ttk.Entry(card, width=30)
        self.setup_user.grid(row=0, column=1, pady=5, padx=10)

        ttk.Label(card, text="Password:").grid(row=1, column=0, sticky="w", pady=5)
        self.setup_pass = ttk.Entry(card, width=30, show="*")
        self.setup_pass.grid(row=1, column=1, pady=5, padx=10)

        ttk.Button(card, text="Create Account", style="Accent.TButton", command=self.create_account).grid(row=2, column=0, columnspan=2, pady=15)

    def create_account(self):
        uname, pwd = self.setup_user.get().strip(), self.setup_pass.get()
        if not uname or not pwd:
            messagebox.showwarning("Missing Info", "Please enter both username and password.")
            return
        save_credentials(uname, pwd)
        messagebox.showinfo("Success", "Account created! Please log in.")
        self.show_login()

    def show_login(self):
        self.clear_container()
        ttk.Label(self.container, text="Login to Rescue Net", style="Header.TLabel").pack(anchor="center", pady=10)

        card = ttk.Frame(self.container, style="Card.TFrame", padding=15)
        card.pack(pady=20)

        ttk.Label(card, text="Password:").grid(row=0, column=0, sticky="w", pady=5)
        self.login_pass = ttk.Entry(card, width=30, show="*")
        self.login_pass.grid(row=0, column=1, pady=5, padx=10)

        login_btn = ttk.Button(card, text="Login", style="Accent.TButton", command=self.attempt_login)
        login_btn.grid(row=1, column=0, columnspan=2, pady=15)

    def attempt_login(self):
        if check_credentials(self.login_pass.get()):
            self.show_main_app()
        else:
            messagebox.showerror("Login Failed", "Invalid password.")

    # -----------------
    # Main App
    # -----------------
    def show_main_app(self):
        self.clear_container()

        ttk.Label(self.container, text="Rescue Net Dashboard", style="Header.TLabel").pack(anchor="center", pady=5)
        ttk.Label(self.container, text="AI-powered emergency lifeline: Medicines • Doctors • Appointments",
                  style="Sub.TLabel").pack(anchor="center", pady=5)

        main_pane = ttk.Panedwindow(self.container, orient="horizontal")
        main_pane.pack(fill="both", expand=True, pady=10)

        # Left panel
        left = ttk.Frame(main_pane, style="Card.TFrame", padding=15)
        main_pane.add(left, weight=3)

        ttk.Label(left, text="Enter your symptoms:").pack(anchor="w", pady=5)
        self.sym_text = tk.Text(left, height=5, wrap="word", font=("Segoe UI", 10))
        self.sym_text.pack(fill="x", pady=5)

        btns = ttk.Frame(left)
        btns.pack(pady=5)
        ttk.Button(btns, text="Get Recommendations", style="Accent.TButton", command=self.on_recommend).grid(row=0, column=0, padx=5)
        ttk.Button(btns, text="Nearby Shops", style="Accent.TButton", command=lambda: self.show_places("medical shops")).grid(row=0, column=1, padx=5)
        ttk.Button(btns, text="Nearby Doctors", style="Accent.TButton", command=lambda: self.show_places("doctors")).grid(row=0, column=2, padx=5)

        ttk.Label(left, text="Recommendations:", font=("Segoe UI", 11, "bold")).pack(anchor="w", pady=(10, 5))
        self.out_list = tk.Listbox(left, height=10, font=("Segoe UI", 10))
        self.out_list.pack(fill="both", expand=True)

        # Right panel
        right = ttk.Frame(main_pane, style="Card.TFrame", padding=15)
        main_pane.add(right, weight=2)

        ttk.Label(right, text="Nearby Places", font=("Segoe UI", 11, "bold")).pack(anchor="w", pady=5)
        self.places_list = tk.Listbox(right, height=10, font=("Segoe UI", 10))
        self.places_list.pack(fill="both", expand=True, pady=5)
        self.places_list.bind("<<ListboxSelect>>", self.on_place_select)

        ttk.Label(right, text="Selected Doctor:", font=("Segoe UI", 10)).pack(anchor="w", pady=5)
        self.appt_name_var = tk.StringVar(value="None")
        ttk.Label(right, textvariable=self.appt_name_var,
                  font=("Segoe UI", 10, "bold"), foreground="#1976d2").pack(anchor="w", pady=2)

        ttk.Button(right, text="Set Appointment", style="Accent.TButton", command=self.on_set_appointment).pack(pady=10)

        self.show_places("Medical shops")

    # -----------------
    # Actions
    # -----------------
    def on_recommend(self):
        text = self.sym_text.get("1.0", "end").strip()
        if not text:
            messagebox.showinfo("No Input", "Enter at least one symptom.")
            return
        recs = get_medicine_recommendations(parse_symptoms(text))
        self.out_list.delete(0, "end")
        if not recs:
            self.out_list.insert("end", "No recommendations found.")
        else:
            for s, meds in recs:
                self.out_list.insert("end", f"{s.capitalize()}: {meds}")

    def show_places(self, place_type):
        self.places_list.delete(0, "end")
        self.current_places = PLACES.get(place_type, [])
        for p in self.current_places:
            self.places_list.insert("end", p["name"])
        self.current_place_type = place_type

    def on_place_select(self, event=None):
        sel = self.places_list.curselection()
        if not sel:
            return
        place = self.current_places[sel[0]]
        messagebox.showinfo(place["name"], f"Contact: {place['number']}")
        if self.current_place_type == "doctors":
            self.appt_name_var.set(place["name"])

    def on_set_appointment(self):
        name = self.appt_name_var.get()
        if name == "None":
            messagebox.showwarning("No Doctor", "Select a doctor first.")
            return
        pref = simpledialog.askstring("Preferred Time", "Enter preferred appointment time (e.g. 2025-09-12 14:30):")
        if not pref:
            return

        def booking_sim():
            time.sleep(1.2)
            self.after(0, lambda: messagebox.showinfo("Confirmed", f"Appointment with {name} at {pref} confirmed!"))

        threading.Thread(target=booking_sim, daemon=True).start()


# -------------------------
# Entrypoint
# -------------------------
if __name__ == '__main__':
    app = RescueNetApp()
    app.mainloop()
