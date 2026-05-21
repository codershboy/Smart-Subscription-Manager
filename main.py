import customtkinter as ctk
from ui.app import SmartSubscriptionApp
from backend.database import setup_database

def main():
    # Ensure database is set up before starting the UI
    setup_database()
    
    # Configure CustomTkinter appearance
    ctk.set_appearance_mode("Dark")  # Options: "System" (standard), "Dark", "Light"
    ctk.set_default_color_theme("blue")  # Themes: "blue" (standard), "green", "dark-blue"
    
    app = SmartSubscriptionApp()
    app.mainloop()

if __name__ == "__main__":
    main()
