import streamlit as st
from streamlit_echarts import st_echarts
import pandas as pd
import numpy as np

# --- 页面基础配置 ---
st.set_page_config(page_title="安全风险管控看板", layout="wide", initial_sidebar_state="collapsed")

# --- 科技感核心 CSS 注入 ---
st.markdown("""
<style>
    /* 全局背景与字体 */
    .main { background-color: #0b0f19; color: #ffffff; }
    [data-testid="stHeader"] { background: rgba(0,0,0,0); }

    /* 顶部导航条 */
    .nav-bar {
        background: rgba(255, 255, 255, 0.03);
        backdrop-filter: blur(10px);
        padding: 15px 25px;
        border-bottom: 1px solid rgba(255,255,255,0.1);
        display: flex;
        justify-content: space-between;
        align-items: center;
        border-radius: 0 0 15px 15px;
        margin-bottom: 25px;
    }

    /* 核心指标卡片样式 */
    .metric-container {
        display: flex;
        gap: 20px;
        margin-bottom: 30px;
    }
    .metric-card {
        flex: 1;
        background: linear-gradient(135deg, rgba(255,255,255,0.05) 0%, rgba(255,255,255,0.01) 100%);
        border: 1px solid rgba(255,255,255,0.1);
        padding: 20px;
        border-radius: 15px;
        position: relative;
    }
    .metric-value { font-size: 24px; font-weight: bold; margin: 10px 0; }
    .metric-label { font-size: 14px; color: rgba(255,255,255,0.6); }
    .metric-icon { position: absolute; right: 20px; top: 20px; font-size: 24px; opacity: 0.5; }

    /* 模拟图片中的高亮边框 */
    .highlight-blue { border-left: 4px solid #38bdf8; }
    .highlight-red { border-left: 4px solid #ef4444; }
    .highlight-green { border-left: 4px solid #22c55e; }

    /* 隐藏原生的 streamlit 元素 */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# --- 顶部状态栏 ---
st.markdown("""
<div class="nav-bar">
    <div style="font-size: 20px; font-weight: bold; letter-spacing: 2px;">
        🛡️ 轨道交通安全风险大数据终端
    </div>
    <div style="font-size: 14px; color: rgba(255,255,255,0.6);">
        当前系统状态: <span style="color: #22c55e;">● 运行良好</span> | 2025-12-27
    </div>
</div>
""", unsafe_allow_html=True)

# --- 第一层：核心指标卡片 ---
cols = st.columns(4)
with cols[0]:
    st.markdown(
        """<div class="metric-card highlight-red"><div class="metric-label">待处理风险</div><div class="metric-value">23 起安全预警</div><div class="metric-icon">⚠️</div></div>""",
        unsafe_allow_html=True)
with cols[1]:
    st.markdown(
        """<div class="metric-card highlight-green"><div class="metric-label">安全运行天数</div><div class="metric-value">1586 天</div><div class="metric-icon">🛡️</div></div>""",
        unsafe_allow_html=True)
with cols[2]:
    st.markdown(
        """<div class="metric-card highlight-blue"><div class="metric-label">全段违章占比</div><div class="metric-value">15% 下降</div><div class="metric-icon">📉</div></div>""",
        unsafe_allow_html=True)
with cols[3]:
    st.markdown(
        """<div class="metric-card highlight-blue"><div class="metric-label">本月巡检完成</div><div class="metric-value">98.2% 已达标</div><div class="metric-icon">✔️</div></div>""",
        unsafe_allow_html=True)

# --- 第二层：趋势图表区域 ---
st.write("")
chart_col1, chart_col2 = st.columns(2)

with chart_col1:
    st.markdown('<p style="color:rgba(255,255,255,0.7); font-weight:bold;">📈 全区风险变动趋势</p>',
                unsafe_allow_html=True)
    options_line1 = {
        "backgroundColor": "transparent",
        "grid": {"top": 40, "bottom": 40, "left": 40, "right": 20},
        "xAxis": {"type": "category", "data": ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
                  "axisLabel": {"color": "#6e7078"}},
        "yAxis": {"type": "value", "splitLine": {"lineStyle": {"color": "rgba(255,255,255,0.05)"}}},
        "series": [{
            "data": [820, 932, 901, 934, 1290, 1330, 1320],
            "type": "line",
            "smooth": True,
            "lineStyle": {"color": "#38bdf8", "width": 3},
            "areaStyle": {"color": "rgba(56, 189, 248, 0.1)"}
        }]
    }
    st_echarts(options=options_line1, height="300px")

with chart_col2:
    st.markdown('<p style="color:rgba(255,255,255,0.7); font-weight:bold;">📊 全段人员合规分析</p>',
                unsafe_allow_html=True)
    options_line2 = {
        "backgroundColor": "transparent",
        "grid": {"top": 40, "bottom": 40, "left": 40, "right": 20},
        "xAxis": {"type": "category", "data": ["07月", "08月", "09月", "10月", "11月", "12月"],
                  "axisLabel": {"color": "#6e7078"}},
        "yAxis": {"type": "value", "splitLine": {"lineStyle": {"color": "rgba(255,255,255,0.05)"}}},
        "series": [{
            "data": [12, 18, 14, 25, 20, 28],
            "type": "line",
            "symbol": "circle",
            "symbolSize": 8,
            "lineStyle": {"color": "#fbbf24", "width": 2},
            "itemStyle": {"color": "#fbbf24"}
        }]
    }
    st_echarts(options=options_line2, height="300px")

# --- 第三层：悬浮式查询面板与结果 ---
st.divider()
query_col, result_col = st.columns([1, 2.5])

with query_col:
    st.markdown("""
    <div style="background:rgba(255,255,255,0.03); padding:20px; border-radius:15px; border:1px solid rgba(255,255,255,0.1);">
        <p style="font-weight:bold; margin-bottom:15px;">🔍 档案快速检索</p>
    </div>
    """, unsafe_allow_html=True)
    search_input = st.text_input("工号/姓名", label_visibility="collapsed", placeholder="输入信息...")
    search_btn = st.button("立即查阅", use_container_width=True)

with result_col:
    if search_input:
        # 模仿图片中的圆环图+信息展示
        st.markdown(f"#### 档案画像: {search_input}")
        res_c1, res_c2 = st.columns([1, 1.5])
        with res_c1:
            pie_options = {
                "series": [{
                    "type": "pie",
                    "radius": ["60%", "90%"],
                    "data": [
                        {"value": 1048, "name": "违章"},
                        {"value": 735, "name": "正常"},
                        {"value": 580, "name": "警告"}
                    ],
                    "label": {"show": False}
                }]
            }
            st_echarts(options=pie_options, height="200px")
        with res_c2:
            st.info("员工状态：重点关注对象 (近3月有2次红线)")
            st.write("工号: T1001 | 部门: 机务段")
    else:
        st.info("请在左侧输入信息进行档案深度透视")