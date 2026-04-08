def 货币转换器(金额,单位,转换单位):
    if 单位 == "人民币":
        if 转换单位 =="美元":
            return 金额/7.2
        elif 转换单位 == "欧元": 
            return 金额/7.8
    elif 单位 =="美元":
        if 转换单位 =="人民币":
            return 金额*7.2
        elif 转换单位 == "欧元":
            return 金额/1.02
    elif 单位 =="欧元":
        if 转换单位 =="美元":
            return 金额*1.02
        if 转换单位 =="人民币":
            return 金额*7.8
    else:
        return"不支持该转换类型"
a = 货币转换器(30,"人民币","欧元")
print(a)