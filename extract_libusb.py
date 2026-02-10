import py7zr
import os
import shutil

archive_path = os.path.join("drivers", "libusb-1.0.22.7z")
extract_path = "temp_libusb"

if not os.path.exists(extract_path):
    os.makedirs(extract_path)

with py7zr.SevenZipFile(archive_path, mode='r') as z:
    z.extractall(path=extract_path)

# Check contents
for root, dirs, files in os.walk(extract_path):
    for file in files:
        print(os.path.join(root, file))

# Copy the correct DLL to root
# Assuming 64-bit python
dll_source = os.path.join(extract_path, "MS64", "dll", "libusb-1.0.dll")
if not os.path.exists(dll_source):
    # Fallback or check structure
    print(f"Could not find {dll_source}")
else:
    shutil.copy(dll_source, "libusb-1.0.dll")
    print(f"Copied {dll_source} to libusb-1.0.dll")

# Cleanup
# shutil.rmtree(extract_path)
