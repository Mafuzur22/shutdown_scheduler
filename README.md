# 🌙 Python Shutdown Timer (System Tray App)

[![Python Version](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Platform](https://img.shields.io/badge/platform-windows%20%7C%20linux-lightgrey)](https://github.com)

A lightweight, **SEO-optimized shutdown scheduler** built with Python. This utility runs silently in the **Windows System Tray**, allowing you to automate power management through a sleek **Dark Mode GUI** without keeping a terminal window open.

---

## ✨ Key Features
* **Background Operation**: Sends the task to the system tray using `pystray` to keep your taskbar clean.
* **Modern Dark UI**: Custom-themed Tkinter interface for intuitive time input.
* **Time-Based Execution**: Schedules exact shutdown via a background thread monitoring.
* **Smart Notifications**: Native desktop alerts, including a **5-minute warning** before shutdown.
* **Zero-Footprint**: Optimized for background execution using the `.pyw` extension to hide the console.

---

## 🛠️ Tech Stack
* **Language:** Python 3.x
* **GUI Framework:** Tkinter (Custom Dark Theme)
* **System Tray:** `pystray`
* **Imaging:** `Pillow` (PIL)
* **Packaging:** `PyInstaller` (for standalone EXE)

---

## 🚀 Installation & Usage

### 1. Clone & Install Dependencies
```bash
git clone [https://github.com/your-username/shutdown-timer.git](https://github.com/your-username/shutdown-timer.git)
cd shutdown-timer
pip install -r requirements.txt
```
### 2. Run Silently
To launch the app without a command prompt:

Executable (.exe) is in dist directory or Download from release

## 📝 How It Works
### Input: A dark-themed GUI asks for a 24-hour format time (HH:MM).

### Thread: The script spawns a background thread to monitor the system clock.

### Tray: The main process moves to the system tray, freeing up your taskbar.

### Action: At the target time, it triggers the OS shutdown command.

## 🤝 Contributing
Contributions are welcome! Whether it's adding a "hibernate" option or refining the UI, feel free to fork and PR.

1. Fork the Project

2. Create your Feature Branch (git checkout -b feature/AmazingFeature)

3. Commit your Changes (git commit -m 'Add some AmazingFeature')

4. Push to the Branch (git push origin feature/AmazingFeature)

4. Open a Pull Request

## 📄 License
Distributed under the MIT License. See LICENSE for more information.