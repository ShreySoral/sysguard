
import psutil as ps


def get_processes():

    processes = []

    for process in ps.process_iter(
        ["pid", "name", "cpu_percent", "memory_info"]
    ):

        try:

            info = process.info

            if info["memory_info"] is None:
                continue

            processes.append({
                "pid": info["pid"],
                "name": info["name"] or "Unknown",
                "cpu": info["cpu_percent"] or 0,
                "memory": round(
                    info["memory_info"].rss / 1024**2,
                    2
                )
            })

        except (
            ps.AccessDenied,
            ps.NoSuchProcess,
            ps.ZombieProcess
        ):

            continue

    return processes
