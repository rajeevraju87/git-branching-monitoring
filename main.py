print("System Monitoring Tool")
from monitor.cpu import check_cpu
from monitor.memory import check_memory

if __name__ == "__main__":
    check_cpu()
    check_memory()
