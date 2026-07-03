import tkinter as tk
from tkinter import messagebox, ttk

# Rule-based knowledge base
rules = {
    "valid_pins": {
        "1234": "Valid PIN",
        "2626": "Valid PIN",
        "2222": "Valid PIN"
    },
    "bills": {
        "higher_education": {"id_length": 8},
        "telecommunication": {"id_length": 8},
        "water": {"id_length": 8},
        "electricity": {"id_length": 8},
        "government_services": {"id_length": 8}
    },
}

# Facts (placeholder/demo users only, not real data)
users = {
    "1234": {"name": "Alex", "id": "01020198894", "balance": 600000},
    "2626": {"name": "Jordan", "id": "01020198894", "balance": 1000000},
    "2222": {"name": "Taylor", "id": "01020198894", "balance": 1000000},
}

# Explanation facility
explanations = {
    "check_pin_success": "The PIN is correct.",
    "check_pin_failure": "The PIN is incorrect.",
    "id_length_failure": "National ID should not be less than 8 digits.",
    "invalid_amount": "Please enter a valid numeric amount.",
    "payment_success": "Payment successful.",
    "check_balance_failure": "You don't have enough balance!"
}


class Cash:
    def __init__(self, master):
        self.master = master
        self.master.title("Cash")
        self.master.geometry("500x400")

        self.current_user = None  # tracks which user is logged in
        self.create_login_screen()

    # Login

    def check_pin(self):
        pin = self.pin_entry.get()
        if pin in rules["valid_pins"]:
            self.current_user = pin  # store logged-in user's pin as their key
            self.show_main_menu()
        else:
            messagebox.showerror("Error", explanations["check_pin_failure"])

    # Validation helpers
  
    def check_id(self, bill_type):
        national_id = self.id_entry.get()
        return len(national_id) >= rules["bills"][bill_type]["id_length"]

    def check_balance(self, amount_str):
        """Validate the amount is numeric and the user has enough balance."""
        try:
            amount = float(amount_str)
        except ValueError:
            messagebox.showerror("Error", explanations["invalid_amount"])
            return False

        user_balance = users[self.current_user]["balance"]
        if amount <= 0:
            messagebox.showerror("Error", explanations["invalid_amount"])
            return False
        if amount > user_balance:
            messagebox.showerror("Error", explanations["check_balance_failure"])
            return False
        return True

    # Bill payment
   
    def pay(self, bill_type):
        amount_str = self.amount_entry.get()

        if not self.check_id(bill_type):
            messagebox.showerror("Error", explanations["id_length_failure"])
            return

        if not self.check_balance(amount_str):
            return  # error message already shown inside check_balance

        # All checks passed - deduct balance and confirm
        amount = float(amount_str)
        users[self.current_user]["balance"] -= amount
        messagebox.showinfo("Payment", explanations["payment_success"])
        self.show_main_menu()

    # Transfer

    def transfer(self):
        amount_str = self.amount_entry.get()

        if not self.check_balance(amount_str):
            return

        amount = float(amount_str)
        users[self.current_user]["balance"] -= amount
        messagebox.showinfo("Payment", explanations["payment_success"])
        self.show_main_menu()

    # Screens
   
    def create_login_screen(self):
        self.clear_screen()

        self.pin_label = tk.Label(self.master, text="Enter your PIN:")
        self.pin_label.pack(pady=5)

        self.pin_entry = tk.Entry(self.master, show="*")
        self.pin_entry.pack(pady=5)

        self.pin_button = ttk.Button(self.master, text="Confirm", command=self.check_pin)
        self.pin_button.pack(pady=10)

        self.exit_button = ttk.Button(self.master, text="Cancel", command=self.master.destroy)
        self.exit_button.pack(pady=10)

    def show_main_menu(self):
        self.clear_screen()

        user_name = users[self.current_user]["name"]
        user_balance = users[self.current_user]["balance"]

        self.welcome_label = tk.Label(self.master, text=f"Welcome, {user_name}!")
        self.welcome_label.pack(pady=5)

        self.balance_label = tk.Label(self.master, text=f"Balance: {user_balance:,.2f}")
        self.balance_label.pack(pady=5)

        self.menu_label = tk.Label(self.master, text="Select from the following options:")
        self.menu_label.pack(pady=10)

        self.bills_button = ttk.Button(self.master, text="Bills", command=self.show_bills_options)
        self.bills_button.pack(pady=10)

        self.qr_button = ttk.Button(self.master, text="Scan QR Code")
        self.qr_button.pack(pady=10)

        self.transfer_button = ttk.Button(self.master, text="Transfer", command=self.show_transfer_options)
        self.transfer_button.pack(pady=10)

        self.exit_button = ttk.Button(self.master, text="Exit", command=self.master.destroy)
        self.exit_button.pack(pady=10)

    def show_bills_options(self):
        self.clear_screen()

        self.bills_label = tk.Label(self.master, text="Select a bill to pay:")
        self.bills_label.pack(pady=10)

        self.he_button = ttk.Button(self.master, text="Higher Education",
                                     command=lambda: self.show_bill_payment_form("higher_education"))
        self.he_button.pack(pady=10)
        self.tel_button = ttk.Button(self.master, text="Telecommunication",
                                      command=lambda: self.show_bill_payment_form("telecommunication"))
        self.tel_button.pack(pady=10)
        self.water_button = ttk.Button(self.master, text="Water",
                                        command=lambda: self.show_bill_payment_form("water"))
        self.water_button.pack(pady=10)
        self.electricity_button = ttk.Button(self.master, text="Electricity",
                                              command=lambda: self.show_bill_payment_form("electricity"))
        self.electricity_button.pack(pady=10)
        self.gov_services_button = ttk.Button(self.master, text="Government Services",
                                               command=lambda: self.show_bill_payment_form("government_services"))
        self.gov_services_button.pack(pady=10)

        self.back_button = ttk.Button(self.master, text="Back", command=self.show_main_menu)
        self.back_button.pack(pady=10)

    def show_bill_payment_form(self, bill_type):
        self.clear_screen()

        self.receiver_label = tk.Label(self.master, text="Receiver:")
        self.receiver_label.pack(pady=5)
        self.receiver_entry = tk.Entry(self.master)
        self.receiver_entry.pack(pady=5)

        self.national_id_label = tk.Label(self.master, text="National ID:")
        self.national_id_label.pack(pady=5)
        self.id_entry = tk.Entry(self.master)
        self.id_entry.pack(pady=5)

        self.student_id_label = tk.Label(self.master, text="Student ID:")
        self.student_id_label.pack(pady=5)
        self.student_id_entry = tk.Entry(self.master)
        self.student_id_entry.pack(pady=5)

        self.amount_label = tk.Label(self.master, text="Amount:")
        self.amount_label.pack(pady=5)
        self.amount_entry = tk.Entry(self.master)
        self.amount_entry.pack(pady=5)

        self.pay_button = ttk.Button(self.master, text="Pay", command=lambda: self.pay(bill_type))
        self.pay_button.pack(pady=10)

        self.back_button = ttk.Button(self.master, text="Back", command=self.show_bills_options)
        self.back_button.pack(pady=10)

    def show_transfer_options(self):
        self.clear_screen()

        self.transfer_label = tk.Label(self.master, text="Transfer your money:")
        self.transfer_label.pack(pady=10)

        self.phone_label = tk.Label(self.master, text="Enter the phone number:")
        self.phone_label.pack(pady=5)
        self.phone_entry = tk.Entry(self.master)
        self.phone_entry.pack(pady=5)

        self.amount_label = tk.Label(self.master, text="Enter the amount:")
        self.amount_label.pack(pady=5)
        self.amount_entry = tk.Entry(self.master)
        self.amount_entry.pack(pady=5)

        self.pay_button = ttk.Button(self.master, text="Transfer", command=self.transfer)
        self.pay_button.pack(pady=10)

        self.back_button = ttk.Button(self.master, text="Back", command=self.show_main_menu)
        self.back_button.pack(pady=10)

    def clear_screen(self):
        for widget in self.master.winfo_children():
            widget.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = Cash(root)
    root.mainloop()
