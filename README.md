
# SysGuard – System Monitoring & Diagnostics Tool

![Python](https://img.shields.io/badge/Python-3-blue)
![SQLite](https://img.shields.io/badge/Database-SQLite-blue)
![Platform](https://img.shields.io/badge/Platform-Windows-lightgrey)
![Version](https://img.shields.io/badge/Version-1.0-green)

## Overview

SysGuard is a desktop-based system monitoring and diagnostics
application designed to assist IT support technicians, service
desk analysts, and computer users in identifying system
performance issues.

The application provides real-time resource monitoring,
rule-based diagnostics, troubleshooting recommendations,
historical performance tracking, and diagnostic report generation
through a user-friendly graphical interface.

## Features

### Dashboard
- Real-time CPU utilisation monitoring
- RAM usage and availability monitoring
- Storage utilisation monitoring
- Overall system health assessment
- Operating system and hardware information
- Automatic performance updates

### System Diagnostics
- Rule-based CPU, memory, and storage analysis
- Normal, Warning, and Critical health classifications
- Automated troubleshooting recommendations
- Exportable diagnostic reports in TXT format

### Process Monitoring
- Real-time running process monitoring
- Process ID (PID) identification
- Individual CPU and memory consumption
- Instant process searching
- Interactive column sorting
- High CPU usage highlighting
- Automatic process table refresh

### Performance History
- SQLite-based historical data storage
- Automatic performance logging
- Manual performance snapshots
- Average resource utilisation statistics
- CSV export for further analysis
- Historical data management

### Settings
- Configurable dashboard refresh intervals
- Configurable process refresh intervals
- Configurable automatic logging intervals
- Persistent user preferences
- Restore default settings

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| Tkinter | Graphical user interface |
| psutil | System resource monitoring |
| SQLite | Historical data storage |
| SQL | Database operations |
| JSON | Persistent configuration |
| CSV | Historical data export |
| PyInstaller | Executable packaging |
| Git and GitHub | Version control |

## Project Structure

```text
SysGuard/
├── main.py
├── monitor.py
├── diagnostics.py
├── processes.py
├── database.py
├── reports.py
├── config.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Application Architecture

| Module | Responsibility |
|---|---|
| main.py | GUI and application coordination |
| monitor.py | System performance and hardware information |
| diagnostics.py | Rule-based system health assessment |
| processes.py | Running process monitoring |
| database.py | SQLite database management |
| reports.py | Diagnostic report generation |
| config.py | Persistent application settings |

The application follows a modular architecture and separation
of concerns to improve maintainability, readability, and
scalability.

## Diagnostic Thresholds

| Resource | Normal | Warning | Critical |
|---|---|---|---|
| CPU | Below 50% | 50% to below 80% | 80% and above |
| RAM | Below 70% | 70% to below 85% | 85% and above |
| Storage | Below 75% | 75% to below 90% | 90% and above |

Diagnostic thresholds provide rule-based indicators and do
not necessarily indicate hardware failure.

## Installation

### Prerequisites

- Python 3.10 or later recommended
- Windows operating system
- Python installation with Tkinter
- pip package manager

### Step 1: Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/SysGuard.git
cd SysGuard
```

### Step 2: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Run the application

```bash
python main.py
```

## Build a Windows Executable

Install PyInstaller:

```bash
pip install pyinstaller
```

Generate the executable:

```bash
python -m PyInstaller --onefile --windowed --name SysGuard main.py
```

The generated executable will be available at:

```text
dist/SysGuard.exe
```

## Data Storage and Privacy

SysGuard stores application settings and monitoring history
locally on the user's computer.

Default Windows storage location:

```text
%LOCALAPPDATA%\SysGuard
```

Stored files:

- sysguard.db
- settings.json

SysGuard does not transmit monitoring data to external servers.

Exported diagnostic reports may contain computer names,
hardware information, and running process details. Users
should review reports before sharing them.

## Practical Use Cases

- IT support and service desk troubleshooting
- Identifying resource-intensive applications
- Monitoring workstation performance
- Investigating high CPU and memory utilisation
- Tracking historical system performance
- Generating diagnostic reports for technical support
- Supporting preventive system maintenance

## Software Engineering Concepts

This project demonstrates practical implementation of:

- Modular software architecture
- Event-driven programming
- GUI development
- Database integration
- CRUD operations
- Exception handling
- Persistent configuration management
- Real-time system monitoring
- File handling and data export
- Software packaging
- Version control

## Limitations

- Primarily designed for Windows.
- Some operating system processes may restrict access.
- Initial CPU readings may be zero until sampling begins.
- Diagnostic recommendations are based on predefined rules.
- High resource utilisation does not always indicate a fault.
- The application does not automatically terminate processes
  or modify system files.

## Future Enhancements

- Historical performance charts
- Custom diagnostic thresholds
- Network performance monitoring
- Battery health monitoring
- Desktop resource utilisation notifications
- PDF diagnostic reports
- Machine learning-based anomaly detection
- Multi-device monitoring

## Developer

**Shrey Soral**

BSc Information Technology  
Curtin University Dubai

## Project Version

Version 1.0
