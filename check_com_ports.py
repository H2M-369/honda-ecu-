import serial.tools.list_ports

print("Searching for COM ports...")
ports = serial.tools.list_ports.comports()
found = False
for port, desc, hwid in ports:
    print(f"{port}: {desc} [{hwid}]")
    found = True
    
if not found:
    print("No COM ports found.")
