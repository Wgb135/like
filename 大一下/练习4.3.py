# 4.3
# for s in range(1,21):
#     print(s)

4.4
# l= list(range(1,1000001))
# for li in l :
#     print(li)

# 4.5
# j=list(range(1,1000001))
# min(j)
# max(j)
# sum(j)
# print(min(j))
# print(max(j))
# print(sum(j))

# 4.6
# for jishu in range(1,21,2):
#     print(jishu)

# 4.7错误解法
# for san in range(3,31,3):
#     print(san)
# 正确解法
list_1=[]
for i in range(1,31):
    if i % 3 == 0 :
        list_1.append(i)

print(list_1)

# 4.8
# q=[li**3 for li in range(1,11)]
# print(q)