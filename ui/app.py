import customtkinter as ctk
import os
from backend.subscription_manager import SubscriptionManager
from ui.add_subscription_dialog import AddSubscriptionDialog
from ui.subscription_card import SubscriptionCard

class SmartSubscriptionApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Smart Subscription Manager")
        self.geometry("900x600")
        self.minsize(800, 500)
        
        # Configure grid layout
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)
        
        self.manager = SubscriptionManager()

        self._create_sidebar()
        self._create_main_area()
        
        self.refresh_subscriptions()

    def _create_sidebar(self):
        self.sidebar_frame = ctk.CTkFrame(self, width=200, corner_radius=0)
        self.sidebar_frame.grid(row=0, column=0, sticky="nsew")
        self.sidebar_frame.grid_rowconfigure(4, weight=1)

        self.logo_label = ctk.CTkLabel(self.sidebar_frame, text="Smart Subscriptions", font=ctk.CTkFont(size=20, weight="bold"))
        self.logo_label.grid(row=0, column=0, padx=20, pady=(20, 10))

        self.add_sub_btn = ctk.CTkButton(self.sidebar_frame, text="Add Subscription", command=self.open_add_dialog)
        self.add_sub_btn.grid(row=1, column=0, padx=20, pady=10)

        self.appearance_mode_label = ctk.CTkLabel(self.sidebar_frame, text="Appearance Mode:", anchor="w")
        self.appearance_mode_label.grid(row=5, column=0, padx=20, pady=(10, 0))
        self.appearance_mode_optionemenu = ctk.CTkOptionMenu(self.sidebar_frame, values=["Dark", "Light", "System"],
                                                               command=self.change_appearance_mode_event)
        self.appearance_mode_optionemenu.grid(row=6, column=0, padx=20, pady=(10, 20))

    def _create_main_area(self):
        self.main_frame = ctk.CTkScrollableFrame(self)
        self.main_frame.grid(row=0, column=1, padx=20, pady=20, sticky="nsew")
        self.main_frame.grid_columnconfigure(0, weight=1)
        
        self.header_label = ctk.CTkLabel(self.main_frame, text="Active Subscriptions", font=ctk.CTkFont(size=24, weight="bold"))
        self.header_label.grid(row=0, column=0, padx=10, pady=(0, 20), sticky="w")
        
        # Container for the cards
        self.cards_frame = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        self.cards_frame.grid(row=1, column=0, sticky="nsew")
        self.cards_frame.grid_columnconfigure(0, weight=1)

    def change_appearance_mode_event(self, new_appearance_mode: str):
        ctk.set_appearance_mode(new_appearance_mode)

    def open_add_dialog(self):
        dialog = AddSubscriptionDialog(self, self.manager)
        self.wait_window(dialog)
        self.refresh_subscriptions()

    def refresh_subscriptions(self):
        # Clear existing cards
        for widget in self.cards_frame.winfo_children():
            widget.destroy()
            
        subscriptions = self.manager.get_all_active_subscriptions()
        
        if not subscriptions:
            empty_label = ctk.CTkLabel(self.cards_frame, text="No active subscriptions found. Add one!", text_color="gray")
            empty_label.grid(row=0, column=0, padx=20, pady=40)
            return

        for i, sub in enumerate(subscriptions):
            card = SubscriptionCard(self.cards_frame, sub_data=sub, manager=self.manager, refresh_callback=self.refresh_subscriptions)
            card.grid(row=i, column=0, pady=10, sticky="ew")
