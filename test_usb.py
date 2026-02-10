import usb.core
import usb.backend.libusb1
import os
import sys
import ctypes

def test_usb():
    print(f"Python Architecture: {sys.maxsize > 2**32}")
    
    # Try to load DLL explicitly first to check for missing dependencies
    dll_name = "libusb-1.0.dll"
    if not os.path.exists(dll_name):
        print(f"Error: {dll_name} not found in current directory")
        return

    try:
        lib = ctypes.CDLL(os.path.abspath(dll_name))
        print(f"Successfully loaded {dll_name} via ctypes")
    except Exception as e:
        print(f"Failed to load {dll_name} via ctypes: {e}")
        return

    # Now try pyusb
    try:
        backend = usb.backend.libusb1.get_backend(find_library=lambda x: os.path.abspath(dll_name))
        if backend is None:
            print("PyUSB could not find/load the backend.")
            return
        
        print(f"Backend loaded: {backend}")
        
        print("Enumerating devices...")
        devs = usb.core.find(find_all=True, backend=backend)
        count = 0
        for dev in devs:
            count += 1
            print(f"Device: {dev}")
        print(f"Found {count} devices.")
        
    except Exception as e:
        print(f"PyUSB Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_usb()
