import ctypes
import os
import sys

os.environ['LIBUSB_DEBUG'] = '4'

# Try to find the DLL
dll_name = r'temp_libusb/MS64/dll/libusb-1.0.dll'
if not os.path.exists(dll_name):
    print(f"{dll_name} not found in current directory.")
    sys.exit(1)

try:
    libusb = ctypes.CDLL(os.path.abspath(dll_name))
except Exception as e:
    print(f"Failed to load DLL: {e}")
    sys.exit(1)

# libusb_init
ctx = ctypes.c_void_p(None)
ret = libusb.libusb_init(ctypes.byref(ctx))
if ret != 0:
    print(f"libusb_init failed: {ret}")
    sys.exit(1)

print("libusb_init success")

# libusb_get_device_list
device_list = ctypes.POINTER(ctypes.c_void_p)()
cnt = libusb.libusb_get_device_list(ctx, ctypes.byref(device_list))

if cnt < 0:
    print(f"libusb_get_device_list failed: {cnt}")
else:
    print(f"libusb_get_device_list found {cnt} devices")
    libusb.libusb_free_device_list(device_list, 1)

libusb.libusb_exit(ctx)
