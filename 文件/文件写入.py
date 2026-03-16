# f = open('h.txt', 'w', encoding="UTF-8")
# f.write("zzaa")
# f.flush()
# f.close()


fr = open('h.txt' ,'r' ,encoding='utf-8')
fw = open('x.txt' ,'w' ,encoding='utf-8')

for line in fw.readlines():
    line.strip()
    if '测试' in line.split(',')[4]:
        continue
    fw.write(line)
fw.close()
fr.close()