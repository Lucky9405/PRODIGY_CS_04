# Safe Keystroke Logger

## Task 04 - Cyber Security Internship @ Prodigy InfoTech

### Overview

This project is a simple and safe Keystroke Logger developed using Python and Tkinter. The application records keys typed inside its own window and allows users to save the recorded text to a file.

### What is a Keylogger?

A keylogger (Keystroke Logger) is a program that records keyboard inputs. It is commonly used for monitoring and debugging purposes with proper authorization and user consent.

In cybersecurity, keyloggers are studied to understand how attackers may collect information and how organizations can protect against such threats.

### Ethical Considerations

This project is designed for educational purposes only.

✅ Records keystrokes only inside the application window
✅ Requires user interaction and consent
✅ Saves logs locally to a text file

❌ Does not run in the background
❌ Does not monitor other applications
❌ Does not collect passwords or sensitive information

### Features

* Records keys typed inside the application window
* Displays typed text in real time
* Saves recorded keystrokes to a text file
* Simple graphical user interface (GUI)
* Safe and ethical implementation

### Technologies Used

* Python 3
* Tkinter (GUI Library)

### How It Works

1. The application window captures keyboard events.
2. Each key pressed inside the window is recorded.
3. The typed content is displayed in the text area.
4. Users can save the recorded text to a file using the Save Logs button.
5. The saved data is stored in `logs.txt`.

### Learning Outcomes

Through this project, I learned:

* Basics of Keystroke Logging
* Keyboard Event Handling in Python
* GUI Development using Tkinter
* File Handling Operations
* User Interaction and Event Management
* Cybersecurity Ethics and Responsible Development

### How to Run

Run the Python file:

```bash
python keylogger.py
```

### Sample Usage

Type text inside the application window:

```text
Hello Cyber Security
Learning Python GUI
```

Click **Save Logs** to store the recorded text in:

```text
logs.txt
```

### Project Structure

```text
PRODIGY_CS_04/
│
├── keylogger.py
├── logs.txt
├── README.md
```

### Internship Details

**Internship:** Cyber Security Internship
**Organization:** Prodigy InfoTech
**Task:** 04 - Simple Keystroke Logger

---

Developed as part of the Prodigy InfoTech Cyber Security Internship Program.
