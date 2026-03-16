# f=open('h.txt','r',encoding="UTF_8")
# print(f.read())
# print(f.readlines())

# for line in f.readlines():
#     line = line.strip()
#     print(line)

# with open('h.txt','r',encoding="UTF_8") as f:
#     f.read()

f = open('it.txt','r',encoding="UTF-8")
# for line in f.readlines():
#     if "it" in line.strip():
num=0
for line in f.readlines():
    line =  line.strip()
    for word in line.strip(" "):
        if 'it' == word:
            num+=1
f.close()
