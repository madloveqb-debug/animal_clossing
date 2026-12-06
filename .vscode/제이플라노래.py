f = open('soy.mp3', 'rb')

f.seek(-128, 2)
data = f.read(128)
print(data[3.33].decode('utf-16'))
f.close()