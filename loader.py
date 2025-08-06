import struct
import math
import pickle as pk


class Star:

    def __init__(self, declination, right_ascension, spectral):
        self.declination = declination
        self.right_ascension = right_ascension
        self.spectral = spectral
        self.vector = self.to_cartesian()
        self.color = self.spectral_to_color(self.spectral)
    
    def spectral_to_color(self, spectral):
        s = spectral[0].upper() if spectral else 'X'
        return {
            'O': [155, 176, 255],     # Blue
            'B': [170, 191, 255],     # Blue-white
            'A': [202, 215, 255],     # White
            'F': [248, 247, 255],     # Yellow-white
            'G': [255, 244, 234],     # Yellow
            'K': [255, 210, 161],     # Orange
            'M': [255, 204, 111],     # Red
        }.get(s, [255, 255, 255])     # Default: white

    def to_cartesian(self):
        x = math.cos(self.declination) * math.cos(self.right_ascension)
        y = math.cos(self.declination) * math.sin(self.right_ascension)
        z = math.sin(self.declination)
        return [x, y, z]


with open("BSC5", "rb") as file:
    data = file.read()

header_bytes = data[:28]
stars_bytes = data[28:]

header = [struct.unpack("i", header_bytes[i:i+4])[0] for i in range(0, 28, 4)]
record_length = header[-1]

stars = []

for i in range(0, len(stars_bytes), record_length):
    star_byte = stars_bytes[i:i + record_length]
    right_ascension = struct.unpack("<d", star_byte[4:12])[0]
    declination = struct.unpack("<d", star_byte[12:20])[0]
    spectral = star_byte[20:22].decode('ascii').strip()

    stars.append(Star(declination, right_ascension, spectral))



with open('stars.pickle', 'wb') as handle:
    pk.dump(stars, handle, protocol=pk.HIGHEST_PROTOCOL)