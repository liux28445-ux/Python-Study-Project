# name = '老王'
# age = 21
# print(f'name={name},age={age}')
#
# class_num = 57
# avg_salary = 122321
# message = "dasdasd,%d,%d" % (class_num, avg_salary)
# print(message)
#
# print('1+1的结果%d' % (1 + 1))

#
# name ='传值'
# stock_price = 198.9
# stock_code ='31241'
# # 股票增长系数因子
# stock_price_daily_growth_factor = 1,2

#
# num1 =10
# num2=15
# print(f'{num1>num2}')
# i=1
# num=0
# while i<=100:
#     num=num+i
#     i+=1
# print(num)

# import random
# num = random.randint(1,100)
# flag = True
# while flag:
#     choose=int(input('请猜数字:'))
#     if choose == num:
#         print('猜对了')
#         flag = False
#     elif choose<=num:
#         print('猜小了')
#     else:
#         print('猜大了')


# name = 'dasdasjdkas'
# for x in name:
#     print(x)

#
# add = lambda  x,y:x+y
# print(add(1,2))


# for i in range(5):
#     print(i)


# for i in range(1,10):
#     for j in range(1,i+1):
#         print(f"{j}*{i}={j*i}\t",end='')
#
#     print()

# import random
# money = 10000
# for i in range (1,21):
#     num  = random.randint(1,10)
#     if num<5:
#         print(f"{i}的绩效分低于5,不能发工资")
#         continue
#     if money>=1000:
#         money-=1000
#         print(f"员工{i},发放工资1000元，工资余额还剩{money}元")
#     else:
#         print("余额不足")
#         break
#
# num  = 100
# def text_a():
#     print(f"{num}")
#
# def text_b():
#     global num
#     num = 200
#     print(f"P{num}")
#
# text_a()
# text_b()
# print(num)

# list1 = [[1,2,3],[4,5,6]]
#
# print(list1[0][1])
# list1 = [1,2,3,4,5,6]
# print(list1.index(1))
#
# # 插入
# list1.insert(6,7)
# print(list1)
#
# list1.append(8)
# print(list1)
#
# # 追加一批
# my_list = [9,10,11,12]
# list1.extend(my_list)
# print(list1)

# list1  = [21,25,21,23,22,20]
# list1.append(31)
# print(list1)
#
# list2 = [20,33,30]
# list1.extend(list2)
# print(list1)
#
# print(list1[0])
# print(list1[-1])
#
#
# print(list1.index(31))
#
# t1 = (1,'hello',True)
# t2 = tuple()
# print(f"t1的类型{type(t1)}")
# import sys
# print(sys.argv)
#
# sys.exit('程序已经退出')
#
# import os
# print(os.getcwd())

# from _datetime import datetime
# print(datetime.now())
# print(datetime.now().strftime('%Y'))

# import json as js
# data ={'name':"老王"}
# print(js.dumps(data))

# import re
# str1 = 'dnaiosnbi2130klndwqa1234'
# print((re.search(r'\d+',str1)).group())

# import requests
# requests.get()
#
# import numpy as  np
# scores = np.array([[85,90],
#                   [78,80],
#                   [92,88]]
#                   )
# math_avg = np.mean(scores[:,0])
# print(math_avg)


# name ='张倩'
# age = 23
# str = '姓名;{}\n年龄：{}'
# print(str.format(name,age))

# import keyword
# print(keyword.kwlist)


# print("abaaa",sep='b',end="\n")
# # 二进制
# print(bin(100))
# # 八进制
# print(oct(10))
# # 十进制
# print(int(0b1100100))
# #十六进制
# print(hex(10))
#定义两个复数类型的变量
# complex_demo = 1 + 2j
# complex_demo1 = 2j
# #通过real和imag属性可以获取复数的实部和虚部
# print(complex_demo1.real)
# print(complex_demo1.imag)
#
# for i in range(1,10):
#     print(i)

# value =10
# format = '我今年%d岁'
# print(format % value)


# str = "All things Are difficult before they Are easy."
# new_str = str.replace('All','all')
# print(new_str)
# print(str.split())

# old = "   Life is short, Use Python  !  "
# print(old.strip())

# text ='python'
# print(text.center(10,"*"))
#
# print(text.ljust(10,"-"))
# print(text.rjust(10,'+'))


# my_list = ['p','y','t','h','o','n']
# # my_list.append('java')
# # print(my_list)
#
# # my_list.extend(['java','c'])
# my_list.insert(1,'c')
# print(my_list)
# li_one = [6,2,5,3]
# li_two = [7,3,5,4]
# li_three = ['python','java','php']
# print(li_one.sort())