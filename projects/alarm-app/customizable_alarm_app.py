#!/usr/bin/env python3
"""
Windows Exercise Reminder Alarm with Customizable Time
A Windows-specific version using built-in Windows toast notifications.
Enhanced with user-configurable alarm time.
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
import random


class AlarmConfig:
    """Configuration constants for the alarm application."""
    DEFAULT_ALARM_HOUR = 15
    DEFAULT_ALARM_MINUTE = 0
    WINDOW_WIDTH = 500
    WINDOW_HEIGHT = 500
    CHECK_INTERVAL = 1.0
    NOTIFICATION_DURATION = 10000
    SNOOZE_MINUTES = 5


class ExerciseSuggestions:
    """Manage exercise suggestions for reminders."""
    
    EXERCISES = [
        "10-minute walk",
        "Stretching routine", 
        "Quick workout",
        "Yoga session",
        "Desk exercises",
        "Stair climbing",
        "Push-ups",
        "Jumping jacks",
        "Deep breathing",
        "Neck rolls"
    ]
    
    @classmethod
    def get_formatted_list(cls):
        """Get formatted exercise list for display."""
        return "\n".join(f"• {exercise}" for exercise in cls.EXERCISES)
    
    @classmethod
    def get_random_suggestion(cls):
        """Get a random exercise suggestion."""
        return random.choice(cls.EXERCISES)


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
        
        # Alarm state and settings
        self.alarm_active = False
        self.alarm_thread = None
        self.alarm_hour = self.config.DEFAULT_ALARM_HOUR
        self.alarm_minute = self.config.DEFAULT_ALARM_MINUTE
        self.snooze_enabled = False
        self.snooze_until = None
        self.last_trigger_day = None
        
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
        self.root.title("Exercise Reminder Alarm - Customizable Time")
        self.root.geometry(f"{self.config.WINDOW_WIDTH}x{self.config.WINDOW_HEIGHT}")
        self.root.resizable(False, False)
        
    def setup_ui(self):
        """Set up the user interface."""
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        self._setup_title(main_frame)
        self._setup_time_display(main_frame)
        self._setup_alarm_time_selector(main_frame)
        self._setup_snooze_settings(main_frame)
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
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
    
    def _setup_time_display(self, parent):
        """Setup current time display."""
        self.time_label = ttk.Label(parent, text="", font=("Arial", 12))
        self.time_label.grid(row=1, column=0, columnspan=3, pady=(0, 10))
    
    def _setup_alarm_time_selector(self, parent):
        """Setup alarm time selection frame."""
        alarm_frame = ttk.LabelFrame(parent, text="Alarm Settings", padding="15")
        alarm_frame.grid(row=2, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 20))
        
        # Current alarm time display
        ttk.Label(alarm_frame, text="Exercise Reminder Time:", font=("Arial", 10, "bold")).grid(row=0, column=0, columnspan=3, sticky=tk.W, pady=(0, 10))
        
        self.alarm_time_label = ttk.Label(
            alarm_frame, 
            text=f"{self.alarm_hour:02d}:{self.alarm_minute:02d}",
            font=("Arial", 14, "bold"),
            foreground="blue"
        )
        self.alarm_time_label.grid(row=1, column=0, columnspan=3, pady=(0, 15))
        
        # Time selection controls
        ttk.Label(alarm_frame, text="Hour:").grid(row=2, column=0, sticky=tk.W, padx=(0, 5))
        self.hour_var = tk.StringVar(value=str(self.alarm_hour))
        self.hour_spinbox = ttk.Spinbox(
            alarm_frame, 
            from_=0, 
            to=23, 
            width=5,
            textvariable=self.hour_var,
            command=self._update_alarm_time
        )
        self.hour_spinbox.grid(row=2, column=1, sticky=tk.W, padx=(0, 10))
        
        ttk.Label(alarm_frame, text="Minute:").grid(row=2, column=2, sticky=tk.W, padx=(10, 5))
        self.minute_var = tk.StringVar(value=str(self.alarm_minute))
        self.minute_spinbox = ttk.Spinbox(
            alarm_frame, 
            from_=0, 
            to=59, 
            width=5,
            textvariable=self.minute_var,
            command=self._update_alarm_time
        )
        self.minute_spinbox.grid(row=2, column=3, sticky=tk.W)
        
        # Update button
        update_btn = ttk.Button(
            alarm_frame,
            text="Update Time",
            command=self._update_alarm_time
        )
        update_btn.grid(row=3, column=0, columnspan=4, pady=(10, 0))
        
        # Quick time presets
        presets_frame = ttk.Frame(alarm_frame)
        presets_frame.grid(row=4, column=0, columnspan=4, pady=(10, 0))
        
        ttk.Label(presets_frame, text="Quick Presets:", font=("Arial", 9)).grid(row=0, column=0, columnspan=4, pady=(0, 5))
        
        preset_times = [
            ("9:00 AM", 9, 0),
            ("12:00 PM", 12, 0),
            ("3:00 PM", 15, 0),
            ("6:00 PM", 18, 0)
        ]
        
        for i, (label, hour, minute) in enumerate(preset_times):
            btn = ttk.Button(
                presets_frame,
                text=label,
                width=8,
                command=lambda h=hour, m=minute: self._set_preset_time(h, m)
            )
            btn.grid(row=1, column=i, padx=2)
    
    def _setup_snooze_settings(self, parent):
        """Setup snooze/repeat settings frame."""
        snooze_frame = ttk.LabelFrame(parent, text="Repeat Settings", padding="15")
        snooze_frame.grid(row=3, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 20))
        
        # Snooze checkbox
        self.snooze_var = tk.BooleanVar(value=False)
        snooze_checkbox = ttk.Checkbutton(
            snooze_frame,
            text=f"Enable 5-minute repeat reminders",
            variable=self.snooze_var,
            command=self._toggle_snooze
        )
        snooze_checkbox.grid(row=0, column=0, columnspan=3, sticky=tk.W, pady=(0, 10))
        
        # Snooze status
        self.snooze_status_label = ttk.Label(
            snooze_frame,
            text="Repeat is disabled",
            font=("Arial", 9),
            foreground="gray"
        )
        self.snooze_status_label.grid(row=1, column=0, columnspan=3, sticky=tk.W, pady=(0, 5))
        
        # Snooze control buttons (initially hidden)
        self.snooze_button_frame = ttk.Frame(snooze_frame)
        self.snooze_button_frame.grid(row=2, column=0, columnspan=3, pady=(5, 0))
        
        self.stop_snooze_button = ttk.Button(
            self.snooze_button_frame,
            text="Stop Repeating",
            command=self._stop_snooze,
            state="disabled"
        )
        self.stop_snooze_button.grid(row=0, column=0, padx=(0, 10))
        
        # Next reminder time display
        self.next_reminder_label = ttk.Label(
            self.snooze_button_frame,
            text="",
            font=("Arial", 9),
            foreground="blue"
        )
        self.next_reminder_label.grid(row=0, column=1)
    
    def _setup_status_display(self, parent):
        """Setup status display."""
        self.status_label = ttk.Label(
            parent,
            text="Alarm is OFF",
            font=("Arial", 12),
            foreground="red"
        )
        self.status_label.grid(row=4, column=0, columnspan=3, pady=(0, 20))
    
    def _setup_control_buttons(self, parent):
        """Setup control buttons."""
        button_frame = ttk.Frame(parent)
        button_frame.grid(row=5, column=0, columnspan=3, pady=(0, 10))
        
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
        test_button.grid(row=6, column=0, columnspan=3, pady=(10, 0))
    
    def _setup_instructions(self, parent):
        """Setup instruction text."""
        instructions = ttk.Label(
            parent,
            text="Set your preferred exercise reminder time above.\nEnable repeat to get reminders every 5 minutes.\nThe app will show Windows notifications and popups.",
            font=("Arial", 9),
            justify="center"
        )
        instructions.grid(row=7, column=0, columnspan=3, pady=(10, 0))
        
    def _update_alarm_time(self):
        """Update the alarm time from user input."""
        try:
            new_hour = int(self.hour_var.get())
            new_minute = int(self.minute_var.get())
            
            # Validate time
            if not (0 <= new_hour <= 23):
                raise ValueError("Hour must be between 0 and 23")
            if not (0 <= new_minute <= 59):
                raise ValueError("Minute must be between 0 and 59")
            
            # Update alarm time
            self.alarm_hour = new_hour
            self.alarm_minute = new_minute
            
            # Update display
            time_str = f"{self.alarm_hour:02d}:{self.alarm_minute:02d}"
            self.alarm_time_label.config(text=time_str)
            
            # Convert to 12-hour format for status
            if self.alarm_hour == 0:
                display_time = f"12:{self.alarm_minute:02d} AM"
            elif self.alarm_hour < 12:
                display_time = f"{self.alarm_hour}:{self.alarm_minute:02d} AM"
            elif self.alarm_hour == 12:
                display_time = f"12:{self.alarm_minute:02d} PM"
            else:
                display_time = f"{self.alarm_hour - 12}:{self.alarm_minute:02d} PM"
            
            if self.alarm_active:
                self.status_label.config(
                    text=f"Alarm is ON - Reminder at {display_time}",
                    foreground="green"
                )
            
            self.logger.info(f"Alarm time updated to {time_str}")
            
        except ValueError as e:
            messagebox.showerror("Invalid Time", f"Please enter valid time values.\n{e}")
            # Reset to current values
            self.hour_var.set(str(self.alarm_hour))
            self.minute_var.set(str(self.alarm_minute))
    
    def _set_preset_time(self, hour, minute):
        """Set alarm time to a preset value."""
        self.hour_var.set(str(hour))
        self.minute_var.set(str(minute))
        self._update_alarm_time()
    
    def _toggle_snooze(self):
        """Toggle snooze functionality."""
        self.snooze_enabled = self.snooze_var.get()
        if self.snooze_enabled:
            self.snooze_status_label.config(
                text="Repeat every 5 minutes is enabled",
                foreground="green"
            )
        else:
            self.snooze_status_label.config(
                text="Repeat is disabled",
                foreground="gray"
            )
            self._stop_snooze()
    
    def _stop_snooze(self):
        """Stop the snooze/repeat functionality."""
        self.snooze_until = None
        self.stop_snooze_button.config(state="disabled")
        self.next_reminder_label.config(text="")
        self.logger.info("Snooze/repeat stopped")
    
    def _schedule_snooze(self):
        """Schedule the next snooze reminder."""
        if self.snooze_enabled:
            self.snooze_until = datetime.datetime.now() + datetime.timedelta(minutes=self.config.SNOOZE_MINUTES)
            self.stop_snooze_button.config(state="normal")
            next_time = self.snooze_until.strftime("%H:%M")
            self.next_reminder_label.config(text=f"Next: {next_time}")
            self.logger.info(f"Snooze scheduled for {next_time}")
    
    def _is_snooze_time(self):
        """Check if it's time for a snooze reminder."""
        if not self.snooze_enabled or not self.snooze_until:
            return False
        current_time = datetime.datetime.now()
        return current_time >= self.snooze_until
        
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
            
            # Update status with current alarm time
            if self.alarm_hour == 0:
                display_time = f"12:{self.alarm_minute:02d} AM"
            elif self.alarm_hour < 12:
                display_time = f"{self.alarm_hour}:{self.alarm_minute:02d} AM"
            elif self.alarm_hour == 12:
                display_time = f"12:{self.alarm_minute:02d} PM"
            else:
                display_time = f"{self.alarm_hour - 12}:{self.alarm_minute:02d} PM"
            
            self.status_label.config(
                text=f"Alarm is ON - Reminder at {display_time}",
                foreground="green"
            )
            self.start_button.config(state="disabled")
            self.stop_button.config(state="normal")
            
            # Start alarm monitoring thread
            self.alarm_thread = threading.Thread(target=self.alarm_monitor, daemon=True)
            self.alarm_thread.start()
            
            self.logger.info(f"Alarm started for {self.alarm_hour:02d}:{self.alarm_minute:02d}")
            messagebox.showinfo("Alarm Started", f"Exercise reminder alarm is now active!\nYou'll be notified at {display_time} daily.")
    
    def stop_alarm(self):
        """Stop the exercise reminder alarm."""
        self.alarm_active = False
        self.status_label.config(text="Alarm is OFF", foreground="red")
        self.start_button.config(state="normal")
        self.stop_button.config(state="disabled")
        
        # Stop snooze as well
        self._stop_snooze()
        
        self.logger.info("Alarm stopped by user")
        messagebox.showinfo("Alarm Stopped", "Exercise reminder alarm has been disabled.")
    
    def _is_alarm_time(self):
        """Check if current time matches alarm time."""
        current_time = datetime.datetime.now()
        return (current_time.hour == self.alarm_hour and 
                current_time.minute == self.alarm_minute and 
                current_time.second == 0)
    
    def alarm_monitor(self):
        """Monitor the time and trigger alarm at configured time."""
        self.logger.info(f"Alarm monitoring started for {self.alarm_hour:02d}:{self.alarm_minute:02d}")
        
        while self.alarm_active:
            try:
                current_time = datetime.datetime.now()
                current_day = current_time.date()
                
                # Check for main alarm time
                if (self._is_alarm_time() and 
                    self.last_trigger_day != current_day):
                    
                    self.trigger_exercise_reminder()
                    self.last_trigger_day = current_day
                    
                    # Schedule first snooze if enabled
                    if self.snooze_enabled:
                        self._schedule_snooze()
                    
                    time.sleep(60)  # Prevent multiple triggers
                
                # Check for snooze time
                elif self._is_snooze_time():
                    self.trigger_snooze_reminder()
                    self._schedule_snooze()  # Schedule next snooze
                    time.sleep(60)  # Prevent multiple triggers
                    
                else:
                    time.sleep(self.config.CHECK_INTERVAL)
                    
            except Exception as e:
                self.logger.error(f"Error in alarm monitor: {e}")
                time.sleep(self.config.CHECK_INTERVAL)
    
    def trigger_exercise_reminder(self):
        """Trigger the exercise reminder notification."""
        try:
            self.logger.info(f"Triggering exercise reminder at {self.alarm_hour:02d}:{self.alarm_minute:02d}")
            self.show_windows_notification()
            self.root.after(0, self.show_exercise_popup)
            self.root.after(0, self.bring_to_front)
        except Exception as e:
            self.logger.error(f"Error showing notification: {e}")
            messagebox.showerror("Notification Error", f"Failed to show reminder: {e}")
    
    def trigger_snooze_reminder(self):
        """Trigger a snooze/repeat reminder notification."""
        try:
            current_time = datetime.datetime.now()
            self.logger.info(f"Triggering snooze reminder at {current_time.strftime('%H:%M')}")
            self.show_windows_snooze_notification()
            self.root.after(0, self.show_snooze_popup)
            self.root.after(0, self.bring_to_front)
        except Exception as e:
            self.logger.error(f"Error showing snooze notification: {e}")
            messagebox.showerror("Notification Error", f"Failed to show snooze reminder: {e}")
    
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
            message = f"It's {self.alarm_hour:02d}:{self.alarm_minute:02d}! Time to do your exercise routine. Stay healthy and active!"
            ps_command = self._get_powershell_notification_command(title, message)
            
            subprocess.Popen([
                "powershell", "-Command", ps_command
            ], creationflags=subprocess.CREATE_NO_WINDOW)
            
        except Exception as e:
            self.logger.error(f"Error showing Windows notification: {e}")
    
    def show_windows_snooze_notification(self):
        """Show Windows snooze notification using PowerShell."""
        try:
            title = "Exercise Reminder! 🔔"
            message = "5-minute reminder: Don't forget to exercise! Your body will thank you."
            ps_command = self._get_powershell_notification_command(title, message)
            
            subprocess.Popen([
                "powershell", "-Command", ps_command
            ], creationflags=subprocess.CREATE_NO_WINDOW)
            
        except Exception as e:
            self.logger.error(f"Error showing Windows snooze notification: {e}")
    
    def show_exercise_popup(self):
        """Show exercise reminder popup in the application."""
        random_exercise = ExerciseSuggestions.get_random_suggestion()
        all_exercises = ExerciseSuggestions.get_formatted_list()
        
        result = messagebox.showinfo(
            "Exercise Reminder",
            f"🏃‍♂️ Time to Exercise! 🏃‍♀️\n\n"
            f"It's {self.alarm_hour:02d}:{self.alarm_minute:02d} - time for your daily exercise!\n"
            f"Stay healthy and keep moving!\n\n"
            f"Today's suggestion: {random_exercise}\n\n"
            f"All exercise options:\n{all_exercises}"
        )
    
    def show_snooze_popup(self):
        """Show snooze reminder popup in the application."""
        random_exercise = ExerciseSuggestions.get_random_suggestion()
        
        current_time = datetime.datetime.now().strftime("%H:%M")
        next_snooze = (datetime.datetime.now() + datetime.timedelta(minutes=self.config.SNOOZE_MINUTES)).strftime("%H:%M")
        
        result = messagebox.askquestion(
            "Exercise Reminder - 5 Min Alert",
            f"🔔 Exercise Reminder! 🔔\n\n"
            f"Time: {current_time}\n"
            f"This is your 5-minute exercise reminder!\n\n"
            f"Quick suggestion: {random_exercise}\n\n"
            f"Next reminder: {next_snooze}\n\n"
            f"Stop repeating reminders?",
            icon='question'
        )
        
        if result == 'yes':
            self._stop_snooze()
    
    def bring_to_front(self):
        """Bring the application window to front."""
        self.root.lift()
        self.root.attributes('-topmost', True)
        self.root.after_idle(self.root.attributes, '-topmost', False)
    
    def test_notification(self):
        """Test the notification system."""
        try:
            title = "Test Notification"
            snooze_status = "enabled" if self.snooze_enabled else "disabled"
            message = f"Exercise reminder system is working correctly!\nAlarm time: {self.alarm_hour:02d}:{self.alarm_minute:02d}\n5-min repeat: {snooze_status}"
            ps_command = self._get_powershell_notification_command(title, message)
            
            subprocess.Popen([
                "powershell", "-Command", ps_command
            ], creationflags=subprocess.CREATE_NO_WINDOW)
            
            messagebox.showinfo("Test", f"Test notification sent!\nAlarm: {self.alarm_hour:02d}:{self.alarm_minute:02d}\nRepeat: {snooze_status}")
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
                self.logger.info("Application closed")
                self.root.destroy()
        else:
            self.logger.info("Application closed")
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
        root.mainloop()
        
    except Exception as e:
        logging.error(f"Error starting application: {e}")
        messagebox.showerror("Error", f"Failed to start application: {e}")


if __name__ == "__main__":
    main()