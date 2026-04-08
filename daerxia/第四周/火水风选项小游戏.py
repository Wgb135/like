import streamlit as st

fire_score = 0
water_score = 0
win_score=0

choice1 = st.radio(
    "迷路时，你更可能：",
    ["立刻往前冲", "停下来观察环境","一边前进一边观察"]
)

choice2 = st.radio(
    "遇到困难时，你更可能：",
    ["直接上手解决，走一步看一步", "先思考解决方法","求助他人"]
)

choice3 = st.radio(
    "遇到分岔路时，你更可能选择：",
    ["阳光充足的平坦大道", "先思考解决方法","求助他人"]
)



if st.button("记录选择"):
    if choice1 == "立刻往前冲":
        fire_score += 10
    elif choice1 == "停下来观察环境":
        water_score += 10
    else:
        win_score += 10
    if choice2 == "直接上手解决，走一步看一步":
        fire_score += 10
    elif choice2 == "先思考解决方法":
        water_score += 10
    else:
        win_score += 10




    st.write(f"当前统计：火 {fire_score} 分，水 {water_score} 分")