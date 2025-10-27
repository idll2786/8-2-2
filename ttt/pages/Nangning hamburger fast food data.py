import streamlit as st
import pandas as pd
import numpy as np
 
map_data={
    'latitude':[22.832566,22.861431,22.843106,22.869621,22.832630],
    'longitude':[108.218958,108.247781,108.267249,108.292269,108.288921]
    }
 
st.map(pd.DataFrame(map_data))
 
import streamlit as st
import pandas as pd
 
data = {
    '店铺':['华莱士西乡塘客运站店','麦当劳莱茵湖店','肯德基华成都市店','汉堡王安吉万达店','德克士广西大学地铁站店'],
    '评分':[3.3,4.4,4.1,4.5,4.8]
}
df = pd.DataFrame(data)
index = pd.Series([1,2,3,4,5], name='序号')
df.index = index
 
st.header("餐厅评分")
st.bar_chart(df, x='店铺')
 
data1={
    '类型':['早餐','午餐','晚餐','宵夜'],
    '华莱士':[10,20,20,15],
    '麦当劳':[15,30,35,25],
    '肯德基':[9,25,35,20],
    '汉堡王':[10,20,30,20],
    '德克士':[8,25,35,20]
}
df1 = pd.DataFrame(data1)
index1 = pd.Series([1,2,3,4], name='序号')
df1.index = index1
st.header("不同类型餐厅价格")
st.line_chart(df1, x='类型')
import streamlit as st
import pandas as pd
data3={
    '用餐时间':['11','12','13','17','18','19','20'],
    '华莱士':[30,60,54,34,45,58,28],
    '麦当劳':[36,71,50,35,88,65,44],
    '肯德基':[17,50,32,40,55,43,20],
    '汉堡王':[22,65,45,50,33,50,60],
    '德克士':[35,55,44,33,71,76,50]
}
df3 = pd.DataFrame(data3)
index3 = pd.Series([1,2,3,4,5,6,7], name='序号')
df3.index = index3
st.header("用餐时间人流量")
st.area_chart(df3, x='用餐时间')
