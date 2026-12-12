# SysGuard – System Monitoring & Diagnostics Tool

![Python](https://img.shields.io/badge/Python-3-blue)
![SQLite](https://img.shields.io/badge/Database-SQLite-blue)
![Platform](https://img.shields.io/badge/Platform-Windows-lightgrey)
![Version](https://img.shields.io/badge/Version-1.0-green)

## Overview

SysGuard is a desktop system monitoring and diagnostics application designed to assist IT support technicians, service desk analysts and computer users in identifying performance issues. It combines real-time resource monitoring, rule-based diagnostics, troubleshooting recommendations, historical tracking and report generation in a graphical interface.

## Features

### Dashboard
- Live CPU, RAM and storage utilisation monitoring
- Overall system health assessment
- Operating system and hardware information
- Automatic performance updates

### System Diagnostics
- Rule-based CPU, memory and storage analysis
- Normal, Warning and Critical health classifications
- Troubleshooting recommendations
- Diagnostic report export in TXT format

### Process Monitoring
- Running process IDs, names, CPU and memory consumption
- Instant process searching and interactive column sorting
- High CPU usage highlighting and automatic refresh

### Performance History
- SQLite-based historical storage and automatic logging
- Manual snapshots and average utilisation statistics
- CSV export and historical data management

### Settings
- Configurable dashboard, process and logging intervals
- Persistent preferences and restore defaults

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| Tkinter | Graphical user interface |
| psutil | System resource monitoring |
| SQLite / SQL | Historical data storage |
| JSON | Persistent configuration |
| CSV | Historical data export |
| PyInstaller | Optional executable packaging |
| Git / GitHub | Version control |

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
| monitor.py | System performance and device information |
| diagnostics.py | Rule-based health assessment |
| processes.py | Running process monitoring |
| database.py | SQLite database management |
| reports.py | Diagnostic report generation |
| config.py | Persistent application settings |

The modular architecture separates monitoring, diagnostics, persistence and presentation to improve maintainability.

## Diagnostic Thresholds

| Resource | Normal | Warning | Critical |
|---|---|---|---|
| CPU | Below 50% | 50% to below 80% | 80% and above |
| RAM | Below 70% | 70% to below 85% | 85% and above |
| Storage | Below 75% | 75% to below 90% | 90% and above |

These thresholds are rule-based indicators, not proof of hardware failure.

## Installation

Prerequisites: Windows, Python 3.10 or later recommended, Tkinter and pip.

```bash
git clone https://github.com/shreysoral/SysGuard.git
cd SysGuard
python -m pip install -r requirements.txt
python main.py
```

## Build a Windows Executable

```bash
python -m pip install pyinstaller
python -m PyInstaller --onefile --windowed --name SysGuard main.py
```

The expected output is `dist/SysGuard.exe`.

## Data Storage and Privacy

Settings and monitoring history are stored locally in `%LOCALAPPDATA%\SysGuard` on Windows, in `settings.json` and `sysguard.db`. The application does not transmit monitoring data to external servers. Exported reports may contain hostnames, hardware information and process details; review them before sharing.

## Practical Use Cases

- IT support and service desk troubleshooting
- Identifying resource-intensive applications
- Monitoring workstation performance
- Investigating high CPU and memory utilisation
- Tracking historical performance
- Generating diagnostic reports for technical support

## Software Engineering Concepts

- Modular architecture and event-driven programming
- GUI development and database integration
- CRUD operations and exception handling
- Persistent configuration management
- System monitoring, file handling and data export
- Version control and optional software packaging

## Limitations

- Primarily designed for Windows; final Windows GUI and executable testing should be completed before release.
- Some operating system processes may restrict access.
- Initial CPU readings may be zero until sampling begins.
- Storage monitoring covers the drive containing the user's home directory.
- Diagnostics use predefined rules; high utilisation does not always indicate a fault.
- The application does not automatically terminate processes or modify system files.

## Future Enhancements

- Historical performance charts
- Custom diagnostic thresholds
- Network and battery monitoring
- Desktop resource utilisation notifications
- PDF diagnostic reports
- Machine learning-based anomaly detection
- Multi-device monitoring

## Developer

**Shrey Soral**  
BSc Information Technology, Curtin University Dubai  
GitHub: [shreysoral](https://github.com/shreysoral)

## Project Version

Version 1.0

