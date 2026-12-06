file1 =  input("AH.png")
file2 = input("ANN.png")
f = open(file1, "rb")
h = open(file2, "wb")

bufsize = 1024
while True:
    buffer_data = f.rad(bufsize)
    if not buffer_data: break
    h.write(buffer_data)
    
f.close(); h.close()
    
        