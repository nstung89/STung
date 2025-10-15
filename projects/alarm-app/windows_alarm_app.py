#!/usr/bin/env python3
"""
Windows Exercise Reminder Alarm (No External Dependencies)
A Windows-specific version using built-in Windows toast notifications.
"""

import tkinter as tk
from tkinter import ttk, messagebox
import datetime
import threading
import time
import subprocess
import sys
import os
import logging


class AlarmConfig:
    """Configuration constants for the alarm application."""
    ALARM_HOUR = 15
    ALARM_MINUTE = 0
    WINDOW_WIDTH = 400
    WINDOW_HEIGHT = 350
    CHECK_INTERVAL = 1.0
    NOTIFICATION_DURATION = 10000


class ExerciseSuggestions:
    """Manage exercise suggestions for reminders."""
    
    EXERCISES = [
        "10-minute walk",
        "Stretching routine", 
        "Quick workout",
        "Yoga session",
        "Desk exercises",
        "Stair climbing"
    ]
    
    @classmethod
    def get_formatted_list(cls):
        """Get formatted exercise list for display."""
        return "\n".join(f"• {exercise}" for exercise in cls.EXERCISES)


class WindowsExerciseAlarmApp:
    def __init__(self, root):
        """
        Initialize the Windows Exercise Alarm Application.
        
        Args:
            root: The main tkinter window
        """
        self.root = root
        self.config = AlarmConfig()
        self._setup_logging()
        self._configure_window()
        
        # Alarm state
        self.alarm_active = False
        self.alarm_thread = None
        
        self.setup_ui()
    
    def _setup_logging(self):
        """Setup logging configuration."""
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler('exercise_alarm.log'),
                logging.StreamHandler()
            ]
        )
        self.logger = logging.getLogger(__name__)
    
    def _configure_window(self):
        """Configure the main window properties."""
        self.root.title("Exercise Reminder Alarm")
        self.root.geometry(f"{self.config.WINDOW_WIDTH}x{self.config.WINDOW_HEIGHT}")
        self.root.resizable(False, False)
        
    def setup_ui(self):
        """Set up the user interface."""
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        self._setup_title(main_frame)
        self._setup_time_display(main_frame)
        self._setup_alarm_settings(main_frame)
        self._setup_status_display(main_frame)
        self._setup_control_buttons(main_frame)
        self._setup_test_button(main_frame)
        self._setup_instructions(main_frame)
        
        self.update_clock()
    
    def _setup_title(self, parent):
        """Setup title label."""
        title_label = ttk.Label(
            parent, 
            text="Exercise Reminder Alarm",
            font=("Arial", 16, "bold")
        )
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))
    
    def _setup_time_display(self, parent):
        """Setup current time display."""
        self.time_label = ttk.Label(parent, text="", font=("Arial", 12))
        self.time_label.grid(row=1, column=0, columnspan=2, pady=(0, 10))
    
    def _setup_alarm_settings(self, parent):
        """Setup alarm settings frame."""
        alarm_frame = ttk.LabelFrame(parent, text="Alarm Settings", padding="10")
        alarm_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 20))
        
        ttk.Label(alarm_frame, text="Exercise Reminder Time:").grid(row=0, column=0, sticky=tk.W)
        ttk.Label(alarm_frame, text=f"{self.config.ALARM_HOUR:02d}:00 (3:00 PM)", 
                 font=("Arial", 12, "bold")).grid(row=1, column=0, sticky=tk.W)
    
    def _setup_status_display(self, parent):
        """Setup status display."""
        self.status_label = ttk.Label(
            parent,
            text="Alarm is OFF",
            font=("Arial", 12),
            foreground="red"
        )
        self.status_label.grid(row=3, column=0, columnspan=2, pady=(0, 20))
    
    def _setup_control_buttons(self, parent):
        """Setup control buttons."""
        button_frame = ttk.Frame(parent)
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
    
    def _setup_test_button(self, parent):
        """Setup test notification button."""
        test_button = ttk.Button(
            parent,
            text="Test Notification",
            command=self.test_notification
        )
        test_button.grid(row=5, column=0, columnspan=2, pady=(10, 0))
    
    def _setup_instructions(self, parent):
        """Setup instructions label."""
        instructions = ttk.Label(
            parent,
            text="This app will show Windows toast notifications\nand popup reminders at 3 PM daily.",
            font=("Arial", 9),
            justify="center"
        )
        instructions.grid(row=6, column=0, columnspan=2, pady=(10, 0))
        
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
            
            self.logger.info("Exercise alarm started")
            messagebox.showinfo("Alarm Started", "Exercise reminder alarm is now active!\nYou'll be notified at 3 PM daily.")
    
    def stop_alarm(self):
        """Stop the exercise reminder alarm."""
        self.alarm_active = False
        self.status_label.config(text="Alarm is OFF", foreground="red")
        self.start_button.config(state="normal")
        self.stop_button.config(state="disabled")
        
        self.logger.info("Exercise alarm stopped")
        messagebox.showinfo("Alarm Stopped", "Exercise reminder alarm has been disabled.")
    
    def _is_alarm_time(self):
        """Check if current time matches alarm time."""
        current_time = datetime.datetime.now()
        return (current_time.hour == self.config.ALARM_HOUR and 
                current_time.minute == self.config.ALARM_MINUTE and 
                current_time.second == 0)
    
    def alarm_monitor(self):
        """Monitor the time and trigger alarm at configured time."""
        self.logger.info("Alarm monitoring started")
        last_trigger_day = None
        
        while self.alarm_active:
            try:
                current_time = datetime.datetime.now()
                current_day = current_time.date()
                
                if (self._is_alarm_time() and 
                    last_trigger_day != current_day):
                    
                    self.trigger_exercise_reminder()
                    last_trigger_day = current_day
                    time.sleep(60)  # Prevent multiple triggers
                else:
                    time.sleep(self.config.CHECK_INTERVAL)
                    
            except Exception as e:
                self.logger.error(f"Error in alarm monitor: {e}")
                time.sleep(self.config.CHECK_INTERVAL)
    
    def trigger_exercise_reminder(self):
        """Trigger the exercise reminder notification."""
        try:
            self.logger.info("Triggering exercise reminder at 3 PM")
            # Show Windows toast notification
            self.show_windows_notification()
            
            # Show popup in the application
            self.root.after(0, self.show_exercise_popup)
            
            # Bring window to front
            self.root.after(0, self.bring_to_front)
            
        except Exception as e:
            self.logger.error(f"Error showing notification: {e}")
            messagebox.showerror("Notification Error", f"Failed to show reminder: {e}")
    
    def _get_powershell_notification_command(self, title, message):
        """Generate PowerShell command for Windows notification."""
        return f'''
        Add-Type -AssemblyName System.Windows.Forms
        $balloon = New-Object System.Windows.Forms.NotifyIcon
        $path = (Get-Process -id $pid).Path
        $balloon.Icon = [System.Drawing.Icon]::ExtractAssociatedIcon($path)
        $balloon.BalloonTipIcon = [System.Windows.Forms.ToolTipIcon]::Info
        $balloon.BalloonTipText = "{message}"
        $balloon.BalloonTipTitle = "{title}"
        $balloon.Visible = $true
        $balloon.ShowBalloonTip({self.config.NOTIFICATION_DURATION})
        Start-Sleep -Seconds 5
        $balloon.Dispose()
        '''
    
    def show_windows_notification(self):
        """Show Windows toast notification using PowerShell."""
        try:
            title = "Exercise Time! 🏃‍♂️"
            message = "It's 3 PM! Time to do your exercise routine. Stay healthy and active!"
            ps_command = self._get_powershell_notification_command(title, message)
            
            subprocess.Popen([
                "powershell", "-Command", ps_command
            ], creationflags=subprocess.CREATE_NO_WINDOW)
            
        except Exception as e:
            self.logger.error(f"Error showing Windows notification: {e}")
    
    def show_exercise_popup(self):
        """Show exercise reminder popup in the application."""
        exercise_list = ExerciseSuggestions.get_formatted_list()
        messagebox.showinfo(
            "Exercise Reminder",
            "🏃‍♂️ Time to Exercise! 🏃‍♀️\n\n"
            "It's 3 PM - time for your daily exercise!\n"
            "Stay healthy and keep moving!\n\n"
            f"Suggested exercises:\n{exercise_list}"
        )
    
    def bring_to_front(self):
        """Bring the application window to front."""
        self.root.lift()
        self.root.attributes('-topmost', True)
        self.root.after_idle(self.root.attributes, '-topmost', False)
    
    def test_notification(self):
        """Test the notification system."""
        try:
            self.logger.info("Testing notification system")
            self.show_windows_notification()
            messagebox.showinfo("Test", "Test notification sent! Check your system tray.")
        except Exception as e:
            self.logger.error(f"Notification test error: {e}")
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
    """Main function to run the Windows Exercise Alarm Application."""
    try:
        # Create the main window
        root = tk.Tk()
        
        # Create the application
        app = WindowsExerciseAlarmApp(root)
        
        # Handle window closing
        root.protocol("WM_DELETE_WINDOW", app.on_closing)
        
        # Center the window on screen
        root.eval('tk::PlaceWindow . center')
        
        # Start the application
        app.logger.info("Starting Exercise Alarm Application")
        root.mainloop()
        
    except Exception as e:
        error_msg = f"Error starting application: {e}"
        print(error_msg)
        try:
            messagebox.showerror("Error", f"Failed to start application: {e}")
        except:
            print("Failed to show error dialog")


if __name__ == "__main__":
    main()