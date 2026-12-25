import platform
import psutil

# Processor information
print("Processor:", platform.processor())
print("Architecture:", platform.machine())

# CPU cores
print("Physical cores:", psutil.cpu_count(logical=False))
print("Logical cores:", psutil.cpu_count(logical=True))

# RAM information
RAM = psutil.virtual_memory()

print("Total RAM:", round(RAM.total / (1024 ** 3), 2), "GB")

# Disk information
HDD = psutil.disk_usage("C:\\")

print("Total Disk Size:", round(HDD.total / (1024 ** 3), 2), "GB")
print("Used Disk Size:", round(HDD.used / (1024 ** 3), 2), "GB")
print("Free Disk Size:", round(HDD.free / (1024 ** 3), 2), "GB")