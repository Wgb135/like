class Student:
    def __init__(self,name,age,zhuanye):
        self.name = name
        self.age = age 
        self.zhuanye = zhuanye
    def introduce(self):
        return f"大家好，我叫{self.name}，我{self.age}岁了，我的专业是{self.zhuanye}."
    def introduce1(self): 
        print(f"大家好，我叫{self.name}，我{self.age}岁了，我的专业是{self.zhuanye}.")
    def 判断(self):
        if self.age>18:
            print(f"{self.name}是成年人。")
        else:
            print(f"{self.name}不是成年人。")

学生1 = Student("小吴",21,"科学教育")
print(学生1.introduce()) # 使用return语句
学生1.introduce1()       # 使用print语句
学生1.判断()