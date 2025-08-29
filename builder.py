# builder.py
from PIL import Image
import struct
from pathlib import Path

def encode_lsb(cover_path, payload_path, stego_path):
    img = Image.open(cover_path).convert("RGB")
    pixels = list(img.getdata())

    payload = Path(payload_path).read_bytes()
    payload_len = len(payload)

    # Prefix with 4-byte length
    data = struct.pack(">I", payload_len) + payload
    bitstream = ''.join(f"{byte:08b}" for byte in data)

    flat_pixels = [c for pixel in pixels for c in pixel]
    if len(bitstream) > len(flat_pixels):
        raise ValueError("❌ Payload too large for cover image")

    for i, bit in enumerate(bitstream):
        flat_pixels[i] = (flat_pixels[i] & ~1) | int(bit)

    new_pixels = [tuple(flat_pixels[i:i+3]) for i in range(0, len(flat_pixels), 3)]
    img.putdata(new_pixels)
    img.save(stego_path)
    print(f"✅ Payload of {payload_len} bytes hidden in {stego_path}")

if __name__ == "__main__":
    encode_lsb("cover.png", "payload_simulator.py", "stego.png")
