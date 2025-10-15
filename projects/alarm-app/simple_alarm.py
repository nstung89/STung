#!/usr/bin/env python3
"""
Simple Exercise Reminder Alarm (Command Line Version)
A simple command-line version of the exercise reminder.
"""

import datetime
import time
from plyer import notification
import signal
import sys


class SimpleExerciseAlarm:
    def __init__(self):
        """Initialize the simple exercise alarm."""
        self.alarm_active = True
        self.setup_signal_handlers()
    
    def setup_signal_handlers(self):
        """Set up signal handlers for graceful shutdown."""
        signal.signal(signal.SIGINT, self.signal_handler)
        signal.signal(signal.SIGTERM, self.signal_handler)
    
    def signal_handler(self, signum, frame):
        """Handle shutdown signals."""
        print("\n💤 Stopping exercise alarm...")
        self.alarm_active = False
        sys.exit(0)
    
    def show_notification(self):
        """Show the exercise reminder notification."""
        try:
            notification.notify(
                title="Exercise Time! 🏃‍♂️",
                message="It's 3 PM! Time to do your exercise routine. Stay healthy and active!",
                timeout=10
            )
            print("🏃‍♂️ Exercise reminder notification sent!")
        except Exception as e:
            print(f"❌ Error showing notification: {e}")
    
    def run(self):
        """Run the alarm monitoring loop."""
        print("🔔 Exercise Reminder Alarm Started!")
        print("⏰ You'll be reminded at 3 PM (15:00) daily to exercise")
        print("⚡ Press Ctrl+C to stop the alarm")
        print("-" * 50)
        
        last_reminder_date = None
        
        while self.alarm_active:
            try:
                current_time = datetime.datetime.now()
                current_date = current_time.date()
                
                # Print current time every minute
                if current_time.second == 0:
                    print(f"⏰ Current time: {current_time.strftime('%Y-%m-%d %H:%M:%S')}")
                
                # Check if it's 3 PM and we haven't reminded today
                if (current_time.hour == 15 and 
                    current_time.minute == 0 and 
                    current_time.second == 0 and
                    last_reminder_date != current_date):
                    
                    print("🎯 EXERCISE TIME!")
                    self.show_notification()
                    last_reminder_date = current_date
                    
                    # Wait a minute to avoid multiple triggers
                    time.sleep(60)
                
                # Sleep for 1 second
                time.sleep(1)
                
            except KeyboardInterrupt:
                break
            except Exception as e:
                print(f"❌ Error in alarm loop: {e}")
                time.sleep(1)
        
        print("💤 Exercise alarm stopped. Stay healthy!")


def main():
    """Main function to run the simple exercise alarm."""
    try:
        # Test notification system first
        print("🧪 Testing notification system...")
        notification.notify(
            title="Test Notification",
            message="Exercise reminder system is working!",
            timeout=3
        )
        print("✅ Notification system working correctly!")
        time.sleep(2)
        
        # Start the alarm
        alarm = SimpleExerciseAlarm()
        alarm.run()
        
    except KeyboardInterrupt:
        print("\n💤 Alarm stopped by user.")
    except Exception as e:
        print(f"❌ Error: {e}")
        print("Make sure you have installed the required dependencies:")
        print("pip install plyer")


if __name__ == "__main__":
    main()