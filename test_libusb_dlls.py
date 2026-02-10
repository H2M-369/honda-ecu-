import usb.core
import usb.backend.libusb1
import os
import sys

dll_names = ['libusb-1.0.dll', 'libusb-1.0-mingw.dll', 'libusb-1.0-msvc.dll']
dll_paths = [os.path.abspath(name) for name in dll_names]

# Also add from temp_libusb if available
temp_paths = [
    os.path.abspath("temp_libusb/MS64/dll/libusb-1.0.dll"),
    os.path.abspath("temp_libusb/MinGW64/dll/libusb-1.0.dll")
]

all_paths = []
for p in dll_paths + temp_paths:
    if os.path.exists(p):
        all_paths.append(p)
    else:
        print(f"Skipping {p} (not found)")

print(f"Testing {len(all_paths)} DLLs...")

for lib_path in all_paths:
    print(f"\n--- Testing: {lib_path} ---")
    try:
        backend = usb.backend.libusb1.get_backend(find_library=lambda x: lib_path)
        if backend is None:
            print("Failed to load backend.")
            continue
        
        print(f"Backend loaded: {backend}")
        
        devs = usb.core.find(find_all=True, backend=backend)
        count = 0
        for dev in devs:
            count += 1
            print(f"Device found: {dev.idVendor:04x}:{dev.idProduct:04x}")
        print(f"Success! Found {count} devices.")
        
    except Exception as e:
        print(f"Error: {e}")
