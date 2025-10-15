# Exercise Reminder Alarm Application

A customizable Python application that reminds you to exercise with Windows notifications and 5-minute repeat functionality.

## ✨ NEW Features

### 🔄 5-Minute Repeat Reminders
- Enable repeat reminders that trigger every 5 minutes after the main alarm
- Perfect for persistent exercise motivation
- Option to stop repeating at any time

### ⏰ Customizable Alarm Time
- Set any time for your exercise reminder (not just 3 PM)
- Quick preset buttons for common times (9 AM, 12 PM, 3 PM, 6 PM)
- Real-time time validation

### 🎯 Enhanced User Interface
- Larger, more intuitive interface
- Clear status indicators
- Visual feedback for all settings

## 🚀 Features

- **Customizable Time**: Set alarm for any hour and minute
- **5-Minute Repeats**: Optional repeat reminders every 5 minutes
- **Desktop Notifications**: Native Windows toast notifications
- **Sound Alerts**: System notification sounds
- **Exercise Suggestions**: Random exercise recommendations
- **Simple GUI Interface**: Easy-to-use graphical interface
- **Background Monitoring**: Runs quietly until alarm time
- **Preset Times**: Quick-select common reminder times

## 📋 Requirements

- Windows 10/11
- Python 3.7+ (tkinter included)
- No external dependencies needed

## 🎮 Quick Start

### Option 1: Easy Launch (Recommended)
1. Double-click `start_enhanced_alarm.bat`
2. The script will find Python automatically
3. If Python isn't installed, follow the on-screen instructions

### Option 2: Manual Launch
1. Install Python from Microsoft Store or python.org
2. Run: `python customizable_alarm_app.py`

## 🔧 How to Use

1. **Set Alarm Time**:
   - Use the hour/minute spinboxes, OR
   - Click a preset time button (9 AM, 12 PM, 3 PM, 6 PM)
   - Click "Update Time" to confirm

2. **Enable 5-Minute Repeats** (Optional):
   - Check "Enable 5-minute repeat reminders"
   - Reminders will continue every 5 minutes after the main alarm
   - Click "Stop Repeating" to disable

3. **Start the Alarm**:
   - Click "Start Alarm"
   - The app will monitor time in the background
   - Status will show "Alarm is ON"

4. **Test Notifications**:
   - Click "Test Notification" to verify system works
   - Check your notification settings if you don't see alerts

## 📱 What Happens When Alarm Triggers

### Main Alarm (At your set time):
- Windows toast notification appears
- Popup window with exercise suggestions
- If repeats enabled: schedules first 5-minute reminder

### Repeat Reminders (Every 5 minutes):
- Shorter notification: "Don't forget to exercise!"
- Popup asks if you want to stop repeating
- Shows time until next reminder

## ⚙️ Settings Explained

- **Alarm Time**: Your main exercise reminder time
- **Repeat Reminders**: Keep getting reminded every 5 minutes
- **Quick Presets**: Common times for different schedules
- **Test Notification**: Verify your notification system works

## 🎯 Exercise Suggestions

The app includes various exercise suggestions:
- 10-minute walk
- Stretching routine
- Quick workout
- Yoga session
- Desk exercises
- Stair climbing
- Push-ups
- Jumping jacks
- Deep breathing
- Neck rolls

## 📁 Files

- `customizable_alarm_app.py` - Main enhanced application
- `start_enhanced_alarm.bat` - Easy launcher script
- `windows_alarm_app.py` - Original simple version
- `simple_alarm.py` - Command-line version
- `INSTALL.md` - Installation instructions

## 🔍 Troubleshooting

### Python Not Found
- Use `start_enhanced_alarm.bat` for automatic detection
- Install Python from Microsoft Store (easiest)
- Or download from python.org and add to PATH

### No Notifications Appearing
- Check Windows notification settings
- Run "Test Notification" to verify
- Ensure notifications are enabled for PowerShell

### App Won't Start
- Verify Python is installed: `python --version`
- Check file permissions
- Run from command prompt to see error messages

## 🛠️ Technical Details

- **Platform**: Windows-specific (uses PowerShell for notifications)
- **Framework**: tkinter (included with Python)
- **Architecture**: Multithreaded (UI + background monitoring)
- **Logging**: Creates `exercise_alarm.log` for troubleshooting

Perfect for maintaining a healthy exercise routine with gentle, persistent reminders!