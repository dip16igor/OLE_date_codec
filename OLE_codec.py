import struct, datetime
raw = b'\x00\x00\x00\x00\xa0\x1C\xe6\x40'   # 8 байт, Little Endian
ole_date = struct.unpack('<d', raw)[0]
base = datetime.datetime(1899, 12, 30)
result = base + datetime.timedelta(days=ole_date)
print(result)
