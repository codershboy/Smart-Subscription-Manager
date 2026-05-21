import customtkinter as ctk
from datetime import datetime
from tkinter import messagebox

class AddSubscriptionDialog(ctk.CTkToplevel):
    def __init__(self, parent, manager, existing_sub=None):
        super().__init__(parent)
        self.manager = manager
        self.existing_sub = existing_sub
        
        title = "Edit Subscription" if existing_sub else "Add New Subscription"
        self.title(title)
        self.geometry("400x500")
        self.resizable(False, False)
        
        # Make the dialog modal
        self.transient(parent)
        self.grab_set()

        self.grid_columnconfigure(0, weight=1)
        
        self._create_widgets()

    def _create_widgets(self):
        title_text = "Edit Subscription" if self.existing_sub else "New Subscription"
        self.title_label = ctk.CTkLabel(self, text=title_text, font=ctk.CTkFont(size=20, weight="bold"))
        self.title_label.grid(row=0, column=0, padx=20, pady=20)
        
        # Name
        self.name_entry = ctk.CTkEntry(self, placeholder_text="Subscription Name (e.g. Netflix)", width=300)
        self.name_entry.grid(row=1, column=0, padx=20, pady=10)
        
        # Pricing
        self.pricing_entry = ctk.CTkEntry(self, placeholder_text="Pricing (e.g. 15.99)", width=300)
        self.pricing_entry.grid(row=2, column=0, padx=20, pady=10)
        
        # Billing Cycle
        self.cycle_var = ctk.StringVar(value=self.existing_sub['billing_cycle'] if self.existing_sub else "Monthly")
        self.cycle_menu = ctk.CTkOptionMenu(self, values=["Monthly", "Yearly", "Weekly"], variable=self.cycle_var, width=300)
        self.cycle_menu.grid(row=3, column=0, padx=20, pady=10)
        
        # Start Date
        start_val = self.existing_sub['start_date'] if self.existing_sub else datetime.now().strftime('%Y-%m-%d')
        self.start_date_entry = ctk.CTkEntry(self, placeholder_text=f"Start Date ({start_val})", width=300)
        self.start_date_entry.insert(0, start_val)
        self.start_date_entry.grid(row=4, column=0, padx=20, pady=10)
        
        # Expiry Date
        self.expiry_date_entry = ctk.CTkEntry(self, placeholder_text="Expiry Date (YYYY-MM-DD)", width=300)
        self.expiry_date_entry.grid(row=5, column=0, padx=20, pady=10)
        
        # Icon Path (Optional)
        # Note: In a real app we might use a file dialog, for now keep it simple.
        self.icon_entry = ctk.CTkEntry(self, placeholder_text="Icon Path (Optional)", width=300)
        self.icon_entry.grid(row=6, column=0, padx=20, pady=10)

        # Populate existing data if editing
        if self.existing_sub:
            self.name_entry.insert(0, self.existing_sub['name'])
            self.pricing_entry.insert(0, str(self.existing_sub['pricing']))
            self.expiry_date_entry.insert(0, self.existing_sub['expiry_date'])
            if self.existing_sub.get('icon_path'):
                self.icon_entry.insert(0, self.existing_sub['icon_path'])

        # Buttons
        self.btn_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.btn_frame.grid(row=7, column=0, padx=20, pady=20)
        
        self.cancel_btn = ctk.CTkButton(self.btn_frame, text="Cancel", fg_color="gray", command=self.destroy)
        self.cancel_btn.grid(row=0, column=0, padx=10)
        
        self.save_btn = ctk.CTkButton(self.btn_frame, text="Save", command=self.save_subscription)
        self.save_btn.grid(row=0, column=1, padx=10)

    def save_subscription(self):
        name = self.name_entry.get().strip()
        pricing_str = self.pricing_entry.get().strip()
        cycle = self.cycle_var.get()
        start = self.start_date_entry.get().strip()
        expiry = self.expiry_date_entry.get().strip()
        icon = self.icon_entry.get().strip()
        
        if not name or not pricing_str or not start or not expiry:
            messagebox.showerror("Error", "Please fill in all required fields.")
            return
            
        try:
            pricing = float(pricing_str)
            # Validate dates
            datetime.strptime(start, '%Y-%m-%d')
            datetime.strptime(expiry, '%Y-%m-%d')
        except ValueError:
            messagebox.showerror("Error", "Invalid pricing or date format. Use YYYY-MM-DD.")
            return
            
        if self.existing_sub:
            self.manager.update_subscription(self.existing_sub['id'], name, pricing, cycle, start, expiry, icon)
        else:
            self.manager.add_subscription(name, pricing, cycle, start, expiry, icon)
            
        self.destroy()
