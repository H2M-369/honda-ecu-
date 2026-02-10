
import serial.tools.list_ports
ports = serial.tools.list_ports.comports()
print(f"Found {len(ports)} ports")
for p in ports:
    print(f"{p.device} - {p.description} - {p.hwid}")
