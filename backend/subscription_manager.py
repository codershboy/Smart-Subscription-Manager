import sqlite3
import pandas as pd
import os
from datetime import datetime
from backend.database import get_connection

class SubscriptionManager:
    def __init__(self):
        self.export_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'exports')
        if not os.path.exists(self.export_dir):
            os.makedirs(self.export_dir)

    def add_subscription(self, name, pricing, billing_cycle, start_date, expiry_date, icon_path=""):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO subscriptions (name, pricing, billing_cycle, start_date, expiry_date, icon_path)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (name, pricing, billing_cycle, start_date, expiry_date, icon_path))
        conn.commit()
        conn.close()

    def get_all_active_subscriptions(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, name, pricing, billing_cycle, start_date, expiry_date, icon_path FROM subscriptions WHERE status='Active'")
        rows = cursor.fetchall()
        conn.close()
        
        subscriptions = []
        for row in rows:
            sub = {
                'id': row[0],
                'name': row[1],
                'pricing': row[2],
                'billing_cycle': row[3],
                'start_date': row[4],
                'expiry_date': row[5],
                'icon_path': row[6],
                'days_remaining': self.calculate_days_remaining(row[5])
            }
            subscriptions.append(sub)
            
        return subscriptions

    def calculate_days_remaining(self, expiry_date_str):
        try:
            expiry_date = datetime.strptime(expiry_date_str, '%Y-%m-%d').date()
            today = datetime.now().date()
            delta = expiry_date - today
            return delta.days
        except ValueError:
            return 0 # Default if there's a parsing error

    def finish_subscription(self, sub_id):
        conn = get_connection()
        cursor = conn.cursor()
        
        # Get subscription details to export first
        cursor.execute("SELECT name, pricing, billing_cycle, start_date, expiry_date FROM subscriptions WHERE id=?", (sub_id,))
        sub_details = cursor.fetchone()
        
        if sub_details:
            # Update status
            cursor.execute("UPDATE subscriptions SET status='Finished' WHERE id=?", (sub_id,))
            conn.commit()
            
            # Export to Excel
            self._export_to_excel(sub_id, sub_details)
            
        conn.close()
        
    def _export_to_excel(self, sub_id, sub_details):
        name, pricing, billing_cycle, start_date, expiry_date = sub_details
        
        data = {
            'Subscription Name': [name],
            'Pricing': [pricing],
            'Billing Cycle': [billing_cycle],
            'Start Date': [start_date],
            'Finish Date (Expiry)': [expiry_date],
            'Date Finished': [datetime.now().strftime('%Y-%m-%d %H:%M:%S')]
        }
        
        try:
            df = pd.DataFrame(data)
            file_name = f"finished_subscription_{name.replace(' ', '_')}_{sub_id}.xlsx"
            file_path = os.path.join(self.export_dir, file_name)
            
            df.to_excel(file_path, index=False)
        except Exception as e:
            from tkinter import messagebox
            messagebox.showerror("Export Error", f"Failed to export subscription to Excel:\n{e}")

    def update_subscription(self, sub_id, name, pricing, billing_cycle, start_date, expiry_date, icon_path):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            UPDATE subscriptions
            SET name=?, pricing=?, billing_cycle=?, start_date=?, expiry_date=?, icon_path=?
            WHERE id=?
        ''', (name, pricing, billing_cycle, start_date, expiry_date, icon_path, sub_id))
        conn.commit()
        conn.close()

    def delete_subscription(self, sub_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM subscriptions WHERE id=?", (sub_id,))
        conn.commit()
        conn.close()
