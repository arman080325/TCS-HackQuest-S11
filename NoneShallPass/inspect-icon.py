
from pathlib import Path
import struct

path = Path(__file__).parent / "embedded-icon.bin"

if not path.exists():
    raise SystemExit(f"Missing file: {path}")

data = path.read_bytes()

print("=== ICO FILE ANALYSIS ===")
print("File:", path)
print("Size:", len(data))

reserved, image_type, count = struct.unpack_from("<HHH", data, 0)

print("Reserved:", reserved)
print("Type:", image_type)
print("Image count:", count)

for i in range(count):
    offset = 6 + i * 16

    width, height, colors, reserved, planes, bpp, size, data_offset = (
        struct.unpack_from("<BBBBHHII", data, offset)
    )

    width = width or 256
    height = height or 256

    print(f"\nImage {i + 1}")
    print("Dimensions:", width, "x", height)
    print("Bits per pixel:", bpp)
    print("Resource size:", size)
    print("Resource offset:", data_offset)

    end = data_offset + size
    print("Resource valid:", end <= len(data))
    print("Trailing bytes:", len(data) - end)

    if data_offset + 4 <= len(data):
        print("Resource signature:", data[data_offset:data_offset + 4].hex())

print("\n=== ANALYSIS COMPLETE ===")
