# import streamlit as st
# import math

# x1=8
# y1=3

# x2=10
# y2=5

# distance=math.sqrt((x1-x2)**2+(y1-y2)**2)
# st.write(f"距离:{distance:.2f}")

import streamlit as st
import math

st.title("🔮 元素匹配器")

# 灵根属性配置 - 只需在这里添加新的灵根属性
SPIRIT_ROOT_CONFIG = [
    {"name": "火", "symbol": "🔥", "color": "#FF4500"},
    {"name": "水", "symbol": "💧", "color": "#1E90FF"},
    {"name": "风", "symbol": "🌪️", "color": "#87CEEB"},
    # 在这里添加新的灵根属性，例如：
    # {"name": "土", "symbol": "🪨", "color": "#8B4513"},
    # {"name": "雷", "symbol": "⚡", "color": "#FFD700"},
    # {"name": "冰", "symbol": "❄️", "color": "#B0E0E6"},
]

# 动态生成滑块输入
user_scores = []
for config in SPIRIT_ROOT_CONFIG:
    score = st.slider(f"你的{config['name']}属性分数", 0, 10, 5, key=config['name'])
    user_scores.append(score)

# 生成纯灵根类型向量
spirit_types = []
for i in range(len(SPIRIT_ROOT_CONFIG)):
    spirit_type = [10 if j == i else 0 for j in range(len(SPIRIT_ROOT_CONFIG))]
    spirit_types.append(spirit_type)

if st.button("开始匹配"):
    # 计算与每种纯灵根类型的距离
    distances = []
    for spirit_type in spirit_types:
        distance = math.sqrt(sum((user_score - spirit_val) ** 2 for user_score, spirit_val in zip(user_scores, spirit_type)))
        distances.append(distance)
    
    min_dist = min(distances)
    
    # 找出所有距离等于最小值的灵根索引
    min_indices = [i for i, dist in enumerate(distances) if abs(dist - min_dist) < 1e-6]
    
    # 根据最小距离的灵根数量判断灵根类型
    if len(min_indices) == len(SPIRIT_ROOT_CONFIG):
        # 全灵根
        st.balloons()
        elements_text = "".join([f"{SPIRIT_ROOT_CONFIG[i]['name']}{SPIRIT_ROOT_CONFIG[i]['symbol']}" for i in min_indices])
        st.success(f"你是一个{elements_text}全灵根属性天才🎇")
    elif len(min_indices) > 1:
        # 多灵根
        st.balloons()
        elements_text = "".join([f"{SPIRIT_ROOT_CONFIG[i]['name']}{SPIRIT_ROOT_CONFIG[i]['symbol']}" for i in min_indices])
        st.success(f"你是一个{elements_text}多灵根属性天才🎇")
    else:
        # 单灵根
        st.balloons()
        spirit_index = min_indices[0]
        st.success(f"恭喜你，你是一个{SPIRIT_ROOT_CONFIG[spirit_index]['name']}灵根天才 {SPIRIT_ROOT_CONFIG[spirit_index]['symbol']}")
