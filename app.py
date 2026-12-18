import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(
    page_title="数据分析小工具",
    page_icon="📊",
    layout="wide"
)

st.title("📊 简单数据分析 Web 应用")
st.write("这是一个使用 Streamlit 构建的演示应用。")

st.sidebar.header("功能设置")
uploaded_file = st.sidebar.file_uploader("上传 CSV 文件", type=["csv"])

if st.sidebar.button("使用示例数据"):
    data = {
        "姓名": ["张三", "李四", "王五", "赵六", "孙七"],
        "语文": [85, 90, 78, 92, 88],
        "数学": [90, 85, 95, 80, 87],
        "英语": [88, 92, 80, 85, 90]
    }
    df = pd.DataFrame(data)
else:
    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)
    else:
        st.info("请在左侧上传 CSV 文件，或点击「使用示例数据」。")
        st.stop()

st.subheader("原始数据")
st.dataframe(df, use_container_width=True)

st.subheader("数据统计信息")
st.write(df.describe())

numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
if numeric_cols:
    selected_col = st.selectbox("选择要绘制图表的数值列", numeric_cols)

    st.subheader(f"{selected_col} 折线图")
    st.line_chart(df[selected_col])

    st.subheader(f"{selected_col} 柱状图")
    st.bar_chart(df[selected_col])

if "姓名" in df.columns:
    name_list = df["姓名"].tolist()
    selected_name = st.multiselect(
        "选择查看的姓名",
        name_list,
        default=name_list
    )
    filtered_df = df[df["姓名"].isin(selected_name)]
    st.subheader("筛选结果")
    st.dataframe(filtered_df, use_container_width=True)

st.success("应用运行成功！")
