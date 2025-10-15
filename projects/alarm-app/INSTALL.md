# Installation Instructions

## Option 1: Windows Version (No External Dependencies)

If you don't have Python installed or want a simple solution:

1. **Install Python from Microsoft Store** (recommended for Windows):
   - Open Microsoft Store
   - Search for "Python 3.11" or "Python 3.12"
   - Click "Get" to install

2. **Or download from python.org**:
   - Go to https://www.python.org/downloads/
   - Download Python 3.11+ for Windows
   - Run the installer and check "Add Python to PATH"

3. **Run the Windows version**:
   ```bash
   python windows_alarm_app.py
   ```

## Option 2: Full-Featured Version (Requires plyer)

For the version with advanced notifications:

1. **Install Python** (see above)

2. **Install the required package**:
   ```bash
   pip install plyer
   ```

3. **Run the application**:
   ```bash
   python alarm_app.py
   ```

## Option 3: Simple Command Line Version

For a lightweight command-line version:

```bash
python simple_alarm.py
```

## Troubleshooting

### If Python is not recognized:
1. Restart your command prompt/PowerShell
2. Check if Python is in your PATH
3. Try using `py` instead of `python`

### If pip is not working:
```bash
py -m pip install plyer
```

### Running the application:
- Double-click the `.py` file if Python is associated
- Or run from command line/PowerShell

## Features Comparison

| Version | GUI | Windows Notifications | Desktop Notifications | Dependencies |
|---------|-----|---------------------|---------------------|--------------|
| windows_alarm_app.py | ✅ | ✅ | ❌ | None (tkinter only) |
| alarm_app.py | ✅ | ❌ | ✅ | plyer |
| simple_alarm.py | ❌ | ❌ | ✅ | plyer |

**Recommendation**: Start with `windows_alarm_app.py` for simplicity.