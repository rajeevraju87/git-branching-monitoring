# monitor/cpu.py
import psutil

def check_cpu():
    usage = psutil.cpu_percent(interval=1)
    print(f"CPU Usage: {usage}%")
