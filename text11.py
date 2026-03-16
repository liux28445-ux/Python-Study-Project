# value = 10
# format = '我今年%d岁'
# print(format % value)

# name = '张浅'
# age = 23
# weight = 65
# string = '姓名:{name}\n年龄:{age}\n体重:{weight}kg'
# print(string.format(name=name,weight=weight,age=age))

# str = 'python'
# word = 'th'
# result = str.find(word)
# print(result)


# str = "All things Are difficult before they Are easy."
# print(str.split(sep="A"))


# old_string = "   Life is short, Use Python  !  "
# print(old_string.strip())
# print(old_string.rstrip())
# print(old_string.lstrip())

# text = 'python'
# c= text.center(10,'*')
# print(c)
#
# ls=[1,2,3]
# print(isinstance(ls))


# my_list = ['p','y','t','h','o','n']
# my_list.append('java')
# # print(my_list)
# my_list.extend(['java','c'])
# print(my_list)

# 定义一个类Car
# class Car:
#     def drive(self):
#         self.wheels = 4  # 定义实例属性

# car = Car()
# car.drive()
# car.wheels = 3
# print(car.wheels)
#
# # 动态添加实例属性color
# car.color = "红色"
# print(car.color)

# class Car:
#     @classmethod
#     def stop(cls):
#         print("w")
# car = Car()
# car.stop()
# Car.stop()\

# # 定义一个类Car
# class Car:
#     @staticmethod
#     def test():
#         print("我是静态方法")
#
#
# car = Car()
# car.test()
# Car.test()

# 定义一个类Car
# class Car:
#     wheels = 3  # 类属性
#
#     @staticmethod
#     def test():
#         print("我是静态方法")
#         print(f"类属性的值={Car.wheels}")  # 在静态方法中访问类属性
#
#
# car = Car()
# car.test()

# class Car:
#     __wheels = 4  # 私有的类属性
#
#     def __drive(self):  # 私有方法
#         print("行驶")
#
#     def test(self):  # 在公有方法中访问私有成员
#         print(f"轿车有{self.__wheels}个轮子")
#         self.__drive()
#
#
# car = Car()
# car.test()

# def text(c):
#     res = c(1,2)
#     print(res)
# text(lambda x,y:x+y)


# def x(c):
#     res = c(1,2)
#     print(res)
# x(lambda x,y:x+y)
