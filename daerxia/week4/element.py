import streamlit as st

profiles = {
    "🔥 火": {"title": "烈焰炼金术士", "desc": "行动快，爆发强"},
    "💧 水": {"title": "潮汐观察者", "desc": "感知细，适应快"},
    "🌪️ 风": {"title": "疾风游侠", "desc": "灵活跳脱，点子很多"},
    "🪨 土": {"title": "大地守卫者", "desc": "稳定耐打，抗压很强"}
}

name = st.text_input("输入你的代号：", "见习炼金术士")
choice = st.selectbox("请选择你的元素：", list(profiles.keys()))

if st.button("开始探测"):
    st.success(f"{name}，你的身份是：{profiles[choice]['title']}")
    st.write(profiles[choice]["desc"])