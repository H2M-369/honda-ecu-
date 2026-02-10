import usb.core
import usb.backend.libusb1
import os
import sys
import ctypes
import ctypes.util

# Enable Debug Logging for libusb
os.environ['LIBUSB_DEBUG'] = '4'

print(f"Python: {sys.version}")
print(f"CWD: {os.getcwd()}")

system_lib = ctypes.util.find_library('libusb-1.0')
print(f"System libusb found: {system_lib}")

# Check local DLLs

# Check for DLLs
dll_name = "libusb-1.0.dll"
dll_mingw = "libusb-1.0-mingw.dll"
dll_msvc = "libusb-1.0-msvc.dll"

print(f"Checking for {dll_name}: {os.path.exists(dll_name)}")
print(f"Checking for {dll_mingw}: {os.path.exists(dll_mingw)}")
print(f"Checking for {dll_msvc}: {os.path.exists(dll_msvc)}")

backend = None
try:
    # Try explicit MSVC load first
    if os.path.exists(dll_msvc):
        print(f"Trying explicit MSVC {dll_msvc}...")
        backend = usb.backend.libusb1.get_backend(find_library=lambda x: os.path.abspath(dll_msvc))
    
    if backend is None:
         # Try default load
        backend = usb.backend.libusb1.get_backend()
        print(f"Default backend load: {backend}")
    
    if backend is None:
        print("Default backend failed. Trying explicit paths...")
        if os.path.exists(dll_mingw):
            print(f"Trying {dll_mingw}...")
            backend = usb.backend.libusb1.get_backend(find_library=lambda x: os.path.abspath(dll_mingw))
        
        if backend is None and os.path.exists(dll_name):
            print(f"Trying {dll_name}...")
            backend = usb.backend.libusb1.get_backend(find_library=lambda x: os.path.abspath(dll_name))
            
    print(f"Final backend object: {backend}")

    if backend:
        print("\nScanning for ALL USB devices...")
        devs = usb.core.find(find_all=True, backend=backend)
        count = 0
        for dev in devs:
            count += 1
            print(f"Device found: VID={hex(dev.idVendor)} PID={hex(dev.idProduct)}")
            try:
                print(f"  Manufacturer: {usb.util.get_string(dev, dev.iManufacturer)}")
                print(f"  Product: {usb.util.get_string(dev, dev.iProduct)}")
            except Exception as e:
                print(f"  Could not read strings: {e}")
        print(f"Total devices found: {count}")
        
        print("\nScanning specifically for FTDI devices (VID=0x0403)...")
        ftdi_devs = usb.core.find(find_all=True, idVendor=0x0403, backend=backend)
        f_count = 0
        for dev in ftdi_devs:
            f_count += 1
            print(f"FTDI Device: Bus {dev.bus} Address {dev.address}")
        print(f"Total FTDI devices found: {f_count}")
            
    else:
        print("CRITICAL: Could not load libusb backend.")

except Exception as e:
    print(f"An error occurred: {e}")
    import traceback
    traceback.print_exc()
