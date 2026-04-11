import psutil

def check_memory():
    mem = psutil.virtual_memory()
    print(f"Memory Usage: {mem.percent}%")
