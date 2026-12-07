import re
import struct

path = "throne-bg.png"
data = open(path, "rb").read()

if not data.startswith(b"\x89PNG\r\n\x1a\n"):
    raise SystemExit("Not a valid PNG")

pos = 8

while pos + 12 <= len(data):
    length = struct.unpack(">I", data[pos:pos+4])[0]
    kind = data[pos+4:pos+8]
    chunk = data[pos+8:pos+8+length]

    if kind in (b"tEXt", b"iTXt", b"zTXt"):
        print("\nMETADATA CHUNK:", kind.decode())
        print(repr(chunk[:2000]))

    pos += length + 12

print("\nPRINTABLE STRINGS:")

for match in re.findall(rb"[\x20-\x7e]{6,}", data):
    print(match[:300].decode("ascii", errors="replace"))

print("\nPNG INSPECTION COMPLETE")
