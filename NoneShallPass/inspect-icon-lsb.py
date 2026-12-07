
from pathlib import Path
import struct

data = Path("embedded-icon.bin").read_bytes()

entry_offset = 6
resource_offset = struct.unpack_from("<I", data, entry_offset + 12)[0]

header_size, width, bmp_height, planes, bpp, compression = (
    struct.unpack_from("<IiiHHI", data, resource_offset)
)

height = abs(bmp_height) // 2
stride = ((width * bpp + 31) // 32) * 4
pixel_offset = resource_offset + header_size

print("=== ICO PIXEL ANALYSIS ===")
print("Dimensions:", width, "x", height)
print("Bits per pixel:", bpp)
print("Compression:", compression)

if bpp != 32 or compression != 0:
    raise SystemExit("Unexpected image encoding; inspect before decoding.")

channels = {"B": [], "G": [], "R": [], "A": []}

for y in range(height):
    row = height - 1 - y
    start = pixel_offset + row * stride

    for x in range(width):
        p = start + x * 4
        for name, index in zip(("B", "G", "R", "A"), range(4)):
            channels[name].append(data[p + index] & 1)

def decode(bits, shift=0):
    bits = bits[shift:]
    result = bytearray()

    for i in range(0, len(bits) - 7, 8):
        value = 0
        for bit in bits[i:i+8]:
            value = (value << 1) | bit
        result.append(value)

    return result

print("\n=== LSB CHANNEL RESULTS ===")

for name, bits in channels.items():
    print(f"\nChannel {name}:")

    for shift in range(8):
        result = decode(bits, shift)
        text = "".join(
            chr(b) if 32 <= b <= 126 else "."
            for b in result
        )

        if any(word in text.lower() for word in
               ("hq11", "secret", "key", "password", "admin")):
            print("Possible clue:", text[:200])
