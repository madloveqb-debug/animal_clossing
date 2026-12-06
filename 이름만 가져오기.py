infile = open("friends.txt", "r", encoding="utf-8")
s = infile.read(3)   #10개 읽기
print(s)
infile.close()