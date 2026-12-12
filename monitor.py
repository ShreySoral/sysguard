
import psutil as ps
import platform
import socket
from pathlib import Path


# Initialise CPU monitoring
ps.cpu_percent(interval=None)


def get_system_info():

    cpu_usage = ps.cpu_percent(interval=None)

    cpu_cores = ps.cpu_count(logical=False)

    ram = ps.virtual_memory()

    disk = ps.disk_usage(str(Path.home().anchor))

    return {
        "cpu_usage": cpu_usage,
        "cpu_cores": cpu_cores,
        "ram_percent": ram.percent,
        "ram_used_gb": round(ram.used / 1024**3, 2),
        "ram_total_gb": round(ram.total / 1024**3, 2),
        "disk_percent": disk.percent,
        "disk_used_gb": round(disk.used / 1024**3, 2),
        "disk_total_gb": round(disk.total / 1024**3, 2)
    }


def get_device_info():

    return {
        "hostname": socket.gethostname(),
        "operating_system": platform.system(),
        "os_version": platform.release(),
        "architecture": platform.machine(),
        "processor": platform.processor() or "Unavailable",
        "physical_cores": ps.cpu_count(logical=False),
        "logical_cores": ps.cpu_count(logical=True)
    }
