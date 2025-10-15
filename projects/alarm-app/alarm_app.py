#!/usr/bin/env python3
"""
Exercise Reminder Alarm Application
A GUI application that reminds you at 3 PM daily to do exercise.
"""

import tkinter as tk
from tkinter import ttk, messagebox
import datetime
import threading
import time
from plyer import notification
import sys


class ExerciseAlarmApp:
    def __init__(self, root):
        """
        Initialize the Exercise Alarm Application.
        
        Args:
            root: The main tkinter window
        """
        self.root = root
        self.root.title("Exercise Reminder Alarm")
        self.root.geometry("400x300")
        self.root.resizable(False, False)
        
        # Alarm state
        self.alarm_active = False
        self.alarm_thread = None
        
        self.setup_ui()
        
    def setup_ui(self):
        """Set up the user interface."""
        # Main frame
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Title
        title_label = ttk.Label(
            main_frame, 
            text="Exercise Reminder Alarm",
            font=("Arial", 16, "bold")
        )
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        # Current time display
        self.time_label = ttk.Label(
            main_frame,
            text="",
            font=("Arial", 12)
        )
        self.time_label.grid(row=1, column=0, columnspan=2, pady=(0, 10))
        
        # Alarm time setting
        alarm_frame = ttk.LabelFrame(main_frame, text="Alarm Settings", padding="10")
        alarm_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 20))
        
        ttk.Label(alarm_frame, text="Exercise Reminder Time:").grid(row=0, column=0, sticky=tk.W)
        ttk.Label(alarm_frame, text="15:00 (3:00 PM)", font=("Arial", 12, "bold")).grid(row=1, column=0, sticky=tk.W)
        
        # Status display
        self.status_label = ttk.Label(
            main_frame,
            text="Alarm is OFF",
            font=("Arial", 12),
            foreground="red"
        )
        self.status_label.grid(row=3, column=0, columnspan=2, pady=(0, 20))
        
        # Control buttons
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=4, column=0, columnspan=2, pady=(0, 10))
        
        self.start_button = ttk.Button(
            button_frame,
            text="Start Alarm",
            command=self.start_alarm,
            width=15
        )
        self.start_button.grid(row=0, column=0, padx=(0, 10))
        
        self.stop_button = ttk.Button(
            button_frame,
            text="Stop Alarm",
            command=self.stop_alarm,
            state="disabled",
            width=15
        )
        self.stop_button.grid(row=0, column=1)
        
        # Test button
        test_button = ttk.Button(
            main_frame,
            text="Test Notification",
            command=self.test_notification
        )
        test_button.grid(row=5, column=0, columnspan=2, pady=(10, 0))
        
        # Start the clock
        self.update_clock()
        
    def update_clock(self):
        """Update the current time display."""
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        current_date = datetime.datetime.now().strftime("%Y-%m-%d")
        self.time_label.config(text=f"{current_date} {current_time}")
        
        # Schedule next update
        self.root.after(1000, self.update_clock)
        
    def start_alarm(self):
        """Start the exercise reminder alarm."""
        if not self.alarm_active:
            self.alarm_active = True
            self.status_label.config(text="Alarm is ON - Exercise reminder at 3 PM", foreground="green")
            self.start_button.config(state="disabled")
            self.stop_button.config(state="normal")
            
            # Start alarm monitoring thread
            self.alarm_thread = threading.Thread(target=self.alarm_monitor, daemon=True)
            self.alarm_thread.start()
            
            messagebox.showinfo("Alarm Started", "Exercise reminder alarm is now active!\nYou'll be notified at 3 PM daily.")
    
    def stop_alarm(self):
        """Stop the exercise reminder alarm."""
        self.alarm_active = False
        self.status_label.config(text="Alarm is OFF", foreground="red")
        self.start_button.config(state="normal")
        self.stop_button.config(state="disabled")
        
        messagebox.showinfo("Alarm Stopped", "Exercise reminder alarm has been disabled.")
    
    def alarm_monitor(self):
        """Monitor the time and trigger alarm at 3 PM."""
        while self.alarm_active:
            current_time = datetime.datetime.now()
            
            # Check if it's 3 PM (15:00)
            if current_time.hour == 15 and current_time.minute == 0 and current_time.second == 0:
                self.trigger_exercise_reminder()
                # Wait 60 seconds to avoid multiple triggers
                time.sleep(60)
            else:
                # Check every second
                time.sleep(1)
    
    def trigger_exercise_reminder(self):
        """Trigger the exercise reminder notification."""
        try:
            # Show desktop notification
            notification.notify(
                title="Exercise Time! 🏃‍♂️",
                message="It's 3 PM! Time to do your exercise routine. Stay healthy and active!",
                timeout=10,
                app_icon=None  # You can add an icon path here
            )
            
            # Show popup in the application
            self.root.after(0, self.show_exercise_popup)
            
        except Exception as e:
            print(f"Error showing notification: {e}")
    
    def show_exercise_popup(self):
        """Show exercise reminder popup in the application."""
        result = messagebox.showinfo(
            "Exercise Reminder",
            "🏃‍♂️ Time to Exercise! 🏃‍♀️\n\n"
            "It's 3 PM - time for your daily exercise!\n"
            "Stay healthy and keep moving!\n\n"
            "Suggested exercises:\n"
            "• 10-minute walk\n"
            "• Stretching routine\n"
            "• Quick workout\n"
            "• Yoga session"
        )
    
    def test_notification(self):
        """Test the notification system."""
        try:
            notification.notify(
                title="Test Notification",
                message="Exercise reminder system is working correctly!",
                timeout=5
            )
            messagebox.showinfo("Test", "Test notification sent!")
        except Exception as e:
            messagebox.showerror("Error", f"Notification error: {e}")
    
    def on_closing(self):
        """Handle application closing."""
        if self.alarm_active:
            result = messagebox.askyesno(
                "Confirm Exit",
                "The alarm is currently active. Do you want to exit anyway?"
            )
            if result:
                self.alarm_active = False
                self.root.destroy()
        else:
            self.root.destroy()


def main():
    """Main function to run the Exercise Alarm Application."""
    try:
        # Create the main window
        root = tk.Tk()
        
        # Create the application
        app = ExerciseAlarmApp(root)
        
        # Handle window closing
        root.protocol("WM_DELETE_WINDOW", app.on_closing)
        
        # Center the window on screen
        root.eval('tk::PlaceWindow . center')
        
        # Start the application
        root.mainloop()
        
    except Exception as e:
        print(f"Error starting application: {e}")
        messagebox.showerror("Error", f"Failed to start application: {e}")


if __name__ == "__main__":
    main()