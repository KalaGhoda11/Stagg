from PIL import Image
import sys
from pathlib import Path

STEG = Path("stego.png")
OUT = Path("extracted_payload.py")

def extract_lsb():
    img = Image.open(STEG).convert("RGB")
    flat_pixels = [c for pixel in img.getdata() for c in pixel]

    bits = ''.join(str(flat_pixels[i] & 1) for i in range(len(flat_pixels)))

    # First 32 bits = length
    length_bits = bits[:32]
    payload_len = int(length_bits, 2)

    print(f"🔎 Extractor read payload_len = {payload_len} bytes")
    print(f"🔎 Image capacity = {len(flat_pixels)//8} bytes approx.")

    payload_bits = bits[32:32 + payload_len*8]
    if len(payload_bits) < payload_len*8:
        print("❌ Payload extraction failed (too short)")
        return False

    # Convert bits back to bytes
    payload = int(payload_bits, 2).to_bytes(payload_len, "big")
    OUT.write_bytes(payload)
    print(f"✅ Extracted payload of {payload_len} bytes to {OUT}")
    return True

if __name__ == "__main__":
    if not extract_lsb():
        sys.exit(1)
