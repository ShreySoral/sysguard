
def check_cpu(cpu):

    if cpu >= 80:

        return {
            "status": "Critical",
            "message": "Very high CPU utilisation.",
            "recommendation": (
                "Inspect resource-intensive processes. "
                "Close unnecessary applications and investigate "
                "sustained CPU usage."
            )
        }

    elif cpu >= 50:

        return {
            "status": "Warning",
            "message": "CPU utilisation is elevated.",
            "recommendation": (
                "Monitor running applications and "
                "reduce unnecessary background activity."
            )
        }

    else:

        return {
            "status": "Normal",
            "message": "CPU utilisation is normal.",
            "recommendation": "No immediate action required."
        }


def check_ram(ram):

    if ram >= 85:

        return {
            "status": "Critical",
            "message": "Available memory is limited.",
            "recommendation": (
                "Close unused applications, reduce browser tabs "
                "and investigate memory-intensive processes."
            )
        }

    elif ram >= 70:

        return {
            "status": "Warning",
            "message": "Memory utilisation is elevated.",
            "recommendation": (
                "Monitor memory consumption and "
                "close unnecessary applications."
            )
        }

    else:

        return {
            "status": "Normal",
            "message": "Memory utilisation is normal.",
            "recommendation": "No immediate action required."
        }


def check_disk(disk):

    if disk >= 90:

        return {
            "status": "Critical",
            "message": "Storage space is critically low.",
            "recommendation": (
                "Review large files, remove unnecessary files "
                "safely and consider additional storage."
            )
        }

    elif disk >= 75:

        return {
            "status": "Warning",
            "message": "Storage utilisation is elevated.",
            "recommendation": (
                "Review storage consumption and "
                "archive unnecessary files."
            )
        }

    else:

        return {
            "status": "Normal",
            "message": "Storage utilisation is normal.",
            "recommendation": "No immediate action required."
        }


def get_overall_health(stats):

    results = [
        check_cpu(stats["cpu_usage"]),
        check_ram(stats["ram_percent"]),
        check_disk(stats["disk_percent"])
    ]

    statuses = [
        result["status"] for result in results
    ]

    if "Critical" in statuses:
        return "Critical"

    elif "Warning" in statuses:
        return "Warning"

    else:
        return "Normal"
