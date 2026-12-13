import os
import psutil


MAX_SYSTEM_MEMORY_PERCENT = 85


def check_memory():
    system = psutil.virtual_memory()
    process = psutil.Process(os.getpid())

    process_memory_mb = process.memory_info().rss / (1024 * 1024)

    return {
        "status": (
            "WARNING"
            if system.percent >= MAX_SYSTEM_MEMORY_PERCENT
            else "HEALTHY"
        ),
        "system_memory_percent": system.percent,
        "available_memory_mb": round(
            system.available / (1024 * 1024), 2
        ),
        "process_memory_mb": round(process_memory_mb, 2)
    }