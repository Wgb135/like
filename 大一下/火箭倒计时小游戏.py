import time

# 倒计时=10
# while 倒计时>0:
#     print(倒计时)
#     倒计时 -= 1
#     time.sleep(1)
# print("发射！🚀")

倒计时1 = list(range(1,11))
倒计时1.reverse()
for 开始倒计时 in 倒计时1 :
    print(开始倒计时)
    time.sleep(1)
print("发射！🚀")

# for 开始倒计时 in 倒计时 :
#     print(开始倒计时)
#     time.sleep(1)
# print("发射！🚀")