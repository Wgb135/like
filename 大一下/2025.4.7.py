# 第一题
# while Ture:
#     num = int(input("请输入一个整数(1~10):"))
#     if num == 5:
#         print("猜对啦！")
#     else:
#         print("try again")

# 第二题
# 猜测次数=3
# while 猜测次数 > 0:
#     num = int(input("请输入一个整数(1~10):"))
#     猜测次数 -=1
#     if num == 5:
#         print("ok!")
#         break
#     else:
#         if 猜测次数 > 0:
#             print("Try again")
#         else:
#             print("Game over!")
  
# 最大猜测字数 = 3 
# 猜测次数 = list(range(最大猜测字数))
# for i in 猜测次数:
#     num = int(input("请输入一个整数(1~10):"))
#     if num == 5:
#          print("ok!")
#          break
#     else:
#         if i < 猜测次数 -1:
#             print("Try again")
#         else:
#             print("Game over!")

# 第三题
# scores = [90,91,92,95,100]
# for i in range(len(scores)):
#     print(f"student{i+1}:{scores[i]}")

# 第四题
scores = []
        
for i in range(1,6):
    score = int(input(f"Enter the {i} score"))
    scores.append(score)
print(scores)

for score in scores:
    if score >= 90:
        evaluaion = "优"
    elif score >= 80:
        evaluaion = "良"
    elif score >= 70:
        evaluaion = "中"
    else:
        evaluaion = "差"
    print(f"成绩{score}的等级是：{evaluaion}")