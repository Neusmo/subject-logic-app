import streamlit as st


# 页面基础配置
st.set_page_config(page_title="新高考选科专业覆盖分析工具", page_icon="🎓", layout="centered")

# 简单样式：标题区 + 彩色结果卡片
st.markdown(
    """
    <style>
    .hero {
        background: linear-gradient(135deg, #0ea5e9, #22c55e);
        color: white;
        padding: 20px 24px;
        border-radius: 16px;
        margin-bottom: 18px;
    }
    .hero h1 {
        margin: 0;
        font-size: 30px;
        font-weight: 800;
    }
    .result-card {
        border-radius: 14px;
        padding: 16px 18px;
        font-size: 17px;
        line-height: 1.6;
        border: 1px solid transparent;
    }
    .card-top {
        background: #ecfdf5;
        border-color: #34d399;
        color: #065f46;
    }
    .card-mid {
        background: #eff6ff;
        border-color: #60a5fa;
        color: #1e3a8a;
    }
    .card-low {
        background: #fff7ed;
        border-color: #fb923c;
        color: #9a3412;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown('<div class="hero"><h1>新高考选科专业覆盖分析工具</h1></div>', unsafe_allow_html=True)

# 可选科目列表
subject_options = ["请选择科目", "物理", "化学", "生物", "地理", "政治", "历史"]

# 三个下拉框
col1, col2, col3 = st.columns(3)
with col1:
    s1 = st.selectbox("科目一", subject_options, index=0)
with col2:
    s2 = st.selectbox("科目二", subject_options, index=0)
with col3:
    s3 = st.selectbox("科目三", subject_options, index=0)

# 点击按钮后执行分析
if st.button("开始分析", type="primary", use_container_width=True):
    chosen_subjects = [s for s in [s1, s2, s3] if s != "请选择科目"]

    # 输入不完整（少于三个）
    if len(chosen_subjects) < 3:
        st.warning("请完整输入三个科目")
    else:
        # 核心逻辑：物理+化学
        if "物理" in chosen_subjects and "化学" in chosen_subjects:
            result = "【理科全才】已解锁 95% 以上专业，包括临床医学、计算机、人工智能等核心理工科。"
            card_class = "card-top"
        # 细化逻辑：只有物理，不含化学
        elif "物理" in chosen_subjects and "化学" not in chosen_subjects:
            result = "【物理偏科】可报考大部分工程类专业，但需注意部分医学院校受限。"
            card_class = "card-mid"
        # 其余情况
        else:
            result = "建议重点关注人文社科或部分特定理学专业。"
            card_class = "card-low"

        st.markdown(
            f'<div class="result-card {card_class}">{result}</div>',
            unsafe_allow_html=True,
        )
