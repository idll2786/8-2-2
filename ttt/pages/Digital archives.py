import streamlit as st

st.title("🦄曙光重临库比介绍—晶芙朵")
st.title("💎基础信息")
st.text("库比ID23031310103")
st.text("注册时间2025年10月20日11:07")
st.text("库比状态:🔋正常")
st.text("当前场地:库比训练营204|安全等级:📕S+")

st.title("🧾技能浏览")
st.metric(label="库比当前等级", value="1级", delta="100")
st.subheader('📊基础属性情况')
c1, c2, c3 = st.columns(3)
c1.metric(label="攻击", value="265🗡️", delta="+1.5⚔️")
c2.metric(label="防御", value="76🛡️", delta="+2.5⚔️")
c3.metric(label="生命", value="🩸4.21k", delta="🩸1k", delta_color="off")
import pandas as pd
import streamlit as st
data = {
    '结晶共鸣-普攻':[87,104,121,139,156],
    '晶核之拥-必杀':[5,6,6.6,7,7.7],
    '平地起峰-被动':[24,26,28,30,32],
}
index = pd.Series(['20级', '50级', '70级', '85级', '100级'], name='晶芙朵')
df = pd.DataFrame(data, index=index)

st.subheader('技能表')
st.table(df)
python_code = '''def hello():st.title("🧾技能浏览")
st.metric(label="库比当前等级", value="1级", delta="100")
st.subheader('📊基础属性情况')
c1, c2, c3 = st.columns(3)
c1.metric(label="攻击", value="265🗡️", delta="+1.5⚔️")
c2.metric(label="防御", value="76🛡️", delta="+2.5⚔️")
c3.metric(label="生命", value="🩸4.21k", delta="🩸1k", delta_color="off")
    
'''
# 默认说明文字样式
st.caption('⚖️最新代码成果')

# 居中对齐的说明文字样式
st.caption('<center>代码块1：Python代码</center>',unsafe_allow_html=True)
st.code(python_code)
