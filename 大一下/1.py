# ---------------2025.3.17-------------------------
# a=3
# b=4
# c=5
# f=6
# if a <b:(这里要有冒号！)
#     print("√")
# elif a<c:
#     print("×")
# if a<f:
#     print("cuo")
# import this
# 香奈儿 = ["wgb","wx0","wzq","xl"](记得逗号分隔开)
# print(香奈儿[2].upper())(upper后面记得加括号，前面几段加点)

# 第五人格=["奈布·萨贝达","伊莱·克拉克","约瑟夫","里奥"]
# print(第五人格)
# 第五人格.remove("约瑟夫")
# print(第五人格)
# 第五人格.append("艾玛·伍兹")
# print(第五人格)
# del(第五人格[2])
# print(第五人格)
# 第五人格.pop()
# print(第五人格)
# 第五人格.insert(2,"伊索·卡尔")
# print(第五人格)
# ------------------end-----------------------------
# ------------------------2025.3.24--------------------
# 旅游=["成都","四川","北京","新疆","海南"]
# enumerate_list=list(enumerate(旅游))
# print(enumerate_list)

# l = list(range(1,1000001))
# print(l)
# s = sum(l)(求和)

# import time
# 水果清单 = ["apple","mango","pear","peach"]
# for 水果 in 水果清单 :
#     print(水果.title())
#     time.sleep(1)

# import time
# 邀请名单 = ["wgb","wx","xl","wzq"]
# for 受邀人 in 邀请名单 :
#     print(受邀人,"欢迎你来参加班长的生日派对")
#     time.sleep(1)
#     print("over!")
# print("over!")

# l = list(range(1,1000001))
# for i in l :
#     print(i)
# ------------end-------------
# ----------------------2025.3.31-----------------
# list_a= ["a","b","c","e","f","g",23,34,54]
# for letter in list_a[:3]:
#     print(letter.title())

# 元组
# mum=(1,2,3,4,5)
# for num in mum :
#     print(num)
# --------------end---------------------------

# --------------------------------2025.04.07-----------------------------
# names = []
# scores = []

# list_a =  [("wang",97),("li",91),("chen",89),("che",100)]

# for name,score in list_a:
#     names.append(name)
#     scores.append(score)

# average = sum(scores)/
# scores.sort(reverse=Ture)
# print(names)
# print(scores)
# -------------------------end---------------------------（未完成）

# --------------------------------2025.4.14----------------------------------
# a1,h1 = 2,7
# a2,h2 = 4,3
# surf_rect1 = a1*h1
# surf_tri11 = a1*h1/2
# print(surf_rect1,surf_tri11)

# def 函数名称 (长,宽):
#     长方形 = 长 * 宽
#     三角形 = 长 * 宽 / 2
#     # return 长方形,三角形 （作用：一、将函数内部的变量传递到函数外；二、终止函数）
#     return 长方形,三角形

# 长1,三1 = 函数名称(a1,h1)
# 长2,三2 = 函数名称(a2,h2)
# print(长1,三1)
# print(长2,三2)

# def 打招呼(name,age):
#     print(f"你好，{name}!你{age}岁了。")

# 打招呼("官保",20)

# import time

# def 火箭小游戏(倒计时):
#     while 倒计时>0:
#         print(倒计时)
#         倒计时 -= 1
#         time.sleep(1)
#     print("发射！🚀")

# 火箭小游戏(15)

# import time

# def 火箭小游戏(倒计时,发射速度,发射前标语="火箭即将发射，现在开始倒计时"):
#     print(f"{发射前标语}")
#     time.sleep(1)
#     while 倒计时>0:
#         print(倒计时)
#         倒计时 -= 1
#         time.sleep(发射速度)
#     print("发射！🚀")

# 火箭小游戏(15,0.5)
# -------------------end------------------------

# --------------------2025.4.27------------------
# 长 = int(input(""))
# 宽 = int(input(""))

# 周长 = 2*(长+宽)
# 面积 = (长*宽)

# print(f"周长为{周长}\面积为{面积}")

# def 长方形周长面颊公式(长,宽):
    # 周长 = 2*(长+宽)
    # 面积 = (长*宽)
    # return 周长,面积 
    # *或者直接
#     return 长*宽,2*(长+宽)
# print(长方形周长面颊公式(5,4))
# print(f"长方形的长为{长方形周长面颊公式(5,4)[0]}.")
# print(f"长方形的宽为{长方形周长面颊公式(5,4)[1]}.")

# class Rectangle:
#     def __init__(self,长,宽):
# # 构造该函数
#         self.长度 = 长
#         self.宽度 = 宽
# # self.后面名称随意命名
#     def 长方形周长面颊公式(self):
#         return self.长度 * self.宽度,2*(self.长度+self.宽度)

# rect_example = Rectangle(6,3)
# rect_example1 = Rectangle(1,3)# # (具象化，实例化)
# print(f"长方形的面积为{rect_example.长方形周长面颊公式()[0]}.")
# print(f"长方形的周长为{rect_example.长方形周长面颊公式()[1]}.")
# print(f"长方形的面积为{rect_example1.长方形周长面颊公式()[0]}.")
# print(f"长方形的周长为{rect_example1.长方形周长面颊公式()[1]}.")
# print(f"长方形的面积为{rect_example.长方形周长面颊公式()[0]}.")

# class Dogs:
#     def __init__(self,name,age):
#         self.name = name
#         self.age = age
#     def dog叫(self):
#         return f"{self.name}{self.age}岁了，它在汪汪叫🐕！"
#         # print(f"宠物狗的名字是{self.name}!狗狗{self.age}岁了。")
#     def dog打滚(self):
#         return f"{self.name}最爱打滚！"
#     def dog睡觉(self):
#         return f"{self.name}最爱睡觉！"


# my_dog = Dogs("旺财",5)
# you_dog = Dogs("饼干",3)

# print(my_dog.dog叫())
# print(you_dog.dog叫())
# print(my_dog.dog睡觉())
# print(you_dog.dog打滚())

# ------------2025.5.26-------------------
# def 函数(a,b):
#     try:
#         result = a/b
#         return result
#     except Exception as 错误 :
#         return f"出现一个{错误}!"

# print(函数(10,"x"))
# print(函数(10,0))
# print(函数(10,5))


# dict = {"name":"Tom","age":18,"gender":"Male"}
# print(dict["name"])

# import numpy as np


# arr1 = np.array([[1,2,3],[4,5,6],[7,8,9]])
# arr2 = np.array([[1,2,3],[4,5,6],[7,8,9]])
# print(arr1*arr2)
# print(np.dot(arr1,arr2))


# -------------------6.9-------------
with open("69.txt","w",encoding="utf-8")as file:
    file.write("zheshi \n")

with open("69.txt","r",encoding="utf-8")as file:
    content = file.read()
    print(content)