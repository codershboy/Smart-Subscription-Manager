import customtkinter as ctk
from PIL import Image
import os
from tkinter import messagebox
from ui.add_subscription_dialog import AddSubscriptionDialog

class SubscriptionCard(ctk.CTkFrame):
    def __init__(self, parent, sub_data, manager, refresh_callback):
        super().__init__(parent, corner_radius=10)
        self.sub_data = sub_data
        self.manager = manager
        self.refresh_callback = refresh_callback
        
        self.grid_columnconfigure(1, weight=1)
        
        self._create_widgets()

    def _create_widgets(self):
        # 1. Icon handling
        icon_path = self.sub_data.get('icon_path', '')
        if icon_path and os.path.exists(icon_path):
            try:
                img = ctk.CTkImage(light_image=Image.open(icon_path), dark_image=Image.open(icon_path), size=(50, 50))
                self.icon_label = ctk.CTkLabel(self, image=img, text="")
            except Exception:
                self.icon_label = ctk.CTkLabel(self, text="📦", font=ctk.CTkFont(size=40))
        else:
            self.icon_label = ctk.CTkLabel(self, text="📦", font=ctk.CTkFont(size=40))
            
        self.icon_label.grid(row=0, column=0, rowspan=2, padx=15, pady=15)

        # 2. Details (Name, Price, Cycle)
        details_frame = ctk.CTkFrame(self, fg_color="transparent")
        details_frame.grid(row=0, column=1, sticky="w", padx=10, pady=(15, 0))
        
        name_label = ctk.CTkLabel(details_frame, text=self.sub_data['name'], font=ctk.CTkFont(size=18, weight="bold"))
        name_label.grid(row=0, column=0, sticky="w")
        
        price_text = f"${self.sub_data['pricing']:.2f} / {self.sub_data['billing_cycle']}"
        price_label = ctk.CTkLabel(details_frame, text=price_text, text_color="red")
        price_label.grid(row=1, column=0, sticky="w")
        
        # 3. Days Remaining (The core offline feature requested)
        days = self.sub_data['days_remaining']
        
        # Color coding days remaining
        if days < 0:
            color = "red"
            days_text = f"EXPIRED ({-days} days ago)"
        elif days <= 3:
            color = "#ff9900" # Orange for warning
            days_text = f"{days} days remain"
        else:
            color = "green"
            days_text = f"{days} days remain"
            
        days_label = ctk.CTkLabel(self, text=days_text, text_color=color, font=ctk.CTkFont(size=14, weight="bold"))
        days_label.grid(row=0, column=2, padx=20, pady=(15, 0), sticky="e")
        
        expiry_label = ctk.CTkLabel(self, text=f"Expires: {self.sub_data['expiry_date']}", text_color="gray", font=ctk.CTkFont(size=12))
        expiry_label.grid(row=1, column=2, padx=20, pady=(0, 15), sticky="e")

        # 4. Actions (Edit, Finish, Delete)
        action_frame = ctk.CTkFrame(self, fg_color="transparent")
        action_frame.grid(row=0, column=3, rowspan=2, padx=15, pady=15)
        
        edit_btn = ctk.CTkButton(action_frame, text="Edit", fg_color="gray", hover_color="darkgray", 
                                   width=130, command=self._edit_sub)
        edit_btn.grid(row=0, column=0, pady=2)

        finish_btn = ctk.CTkButton(action_frame, text="Finish Subscription", fg_color="green", hover_color="darkgreen", 
                                   width=130, command=self._finish_sub)
        finish_btn.grid(row=1, column=0, pady=2)
        
        delete_btn = ctk.CTkButton(action_frame, text="Delete", fg_color="darkred", hover_color="red", 
                                   width=130, command=self._delete_sub)
        delete_btn.grid(row=2, column=0, pady=2)
        
    def _edit_sub(self):
        # The parent or app usually handles top level windows properly, we create it relative to the card's root
        dialog = AddSubscriptionDialog(self.winfo_toplevel(), self.manager, existing_sub=self.sub_data)
        self.winfo_toplevel().wait_window(dialog)
        self.refresh_callback()

    def _finish_sub(self):
        confirm = messagebox.askyesno("Confirm", f"Finish '{self.sub_data['name']}'? Details will be exported to Excel.")
        if confirm:
            self.manager.finish_subscription(self.sub_data['id'])
            self.refresh_callback()

    def _delete_sub(self):
        confirm = messagebox.askyesno("Confirm", f"Permanently delete '{self.sub_data['name']}'? (No export)")
        if confirm:
            self.manager.delete_subscription(self.sub_data['id'])
            self.refresh_callback()
