# 🚀 Cloud Automation Project (DevOps Simulation)

## 📌 Overview
This project simulates a cloud automation system inspired by AWS services.
It demonstrates how modern cloud systems automatically detect issues and apply fixes without human intervention.

---

## 🎯 Objectives
- Automate security fixes
- Monitor system behavior
- Trigger actions based on events
- Simulate cloud DevOps architecture locally

---

## ⚙️ Features

### 🔐 Storage Security Automation
- Detects insecure configuration (`public=true`)
- Automatically fixes it (`public=false`)
- Event-driven using file monitoring (watchdog)

### 👀 Event-Driven System
- Watches file changes in real-time
- Automatically triggers security fixes

### 📊 Logging System
- Tracks all system actions
- Stores logs in `logs/system.log`

### 🧠 CPU Monitoring & Optimization
- Monitors system CPU usage
- Detects idle state
- Simulates auto shutdown behavior

---

## 🧱 Architecture

---

## 🛠️ Tech Stack
- Python
- psutil
- watchdog
- Local filesystem simulation

---

## ▶️ How to Run

### Install dependencies
```bash
pip install watchdog psutil
python scripts/watcher.py
python scripts/cpu_monitor.py

---

# 🟢 STEP 2 — Save file

Press:
- CTRL + S
- Close Notepad

---

# 🟢 STEP 3 — Create `.gitignore`

Now run:

```bash id="gitignore1"
notepad .gitignore
__pycache__/
*.log