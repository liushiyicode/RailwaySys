import streamlit as st
import pandas as pd

# 1. 设置页面高端深色主题
st.set_page_config(page_title="铁路安全风险大数据分析", layout="wide")

# 2. 侧边栏搜索
with st.sidebar:
    st.title("🛡️ 检索终端")
    query = st.text_input("输入工号或姓名")
    st.button("执行全库分析")

# 3. 顶部大屏指标
col1, col2, col3 = st.columns(3)
col1.metric("本月违章", "12 起", "+2")
col2.metric("安全生产", "1542 天", "稳定")
col3.metric("风险预警", "高危", delta_color="inverse")

# 4. 展示档案 (模拟)
if query:
    st.header(f"员工档案画像：{query}")
    # 这里可以直接调用 Echarts