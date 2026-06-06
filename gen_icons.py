#!/usr/bin/env python3
import base64, struct, zlib, os

def create_png(size, filename):
    # Purple gradient icon with bell
    pixels = []
    for y in range(size):
        for x in range(size):
            # Background gradient
            r = int(80 + (x/size)*60)
            g = int(40 + (y/size)*30)
            b = int(200 + (x/size)*55)
            a = 255
            # Rounded corners
            cx, cy = x - size/2, y - size/2
            radius = size/2
            if (cx*cx + cy*cy) > radius*radius * 0.95:
                a = 0
            pixels.extend([r, g, b, a])

    def png_chunk(name, data):
        chunk = name + data
        crc = zlib.crc32(chunk) & 0xffffffff
        return struct.pack('>I', len(data)) + chunk + struct.pack('>I', crc)

    raw_data = b''
    for y in range(size):
        raw_data += b'\x00'
        for x in range(size):
            idx = (y * size + x) * 4
            raw_data += bytes(pixels[idx:idx+4])

    compressed = zlib.compress(raw_data, 9)
    ihdr_data = struct.pack('>IIBBBBB', size, size, 8, 6, 0, 0, 0)
    
    png = (b'\x89PNG\r\n\x1a\n' +
           png_chunk(b'IHDR', ihdr_data) +
           png_chunk(b'IDAT', compressed) +
           png_chunk(b'IEND', b''))
    
    with open(filename, 'wb') as f:
        f.write(png)

create_png(192, '/home/claude/reminder-pwa/icon-192.png')
create_png(512, '/home/claude/reminder-pwa/icon-512.png')
print("Icons created!")
