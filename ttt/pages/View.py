import streamlit as st

images=[
    {
        'ur1':'https://www.evoote.com/wp-content/uploads/2023/06/20230610090245-64843c35e062a.jpg',
        'parm':'风景1'
    },
    {
        'ur1':'https://www.evoote.com/wp-content/uploads/2023/06/20230610090247-64843c37c1a12.jpg',
        'parm':'风景2'
    },
    {
        'ur1':'https://www.evoote.com/wp-content/uploads/2023/06/20230610090248-64843c382c72e.jpg',
        'parm':'风景3'
    }
        
]
if 'ind' not in st.session_state:
    st.session_state['ind']=0



def nextImg():
    st.session_state['ind']=(st.session_state['ind']+1)%len(images)

def nextImg():
    st.session_state['ind']=(st.session_state['ind']-1)%len(images)
st.image(images[st.session_state['ind']]['ur1'],caption=images[st.session_state['ind']]['parm'])


c1,c2=st.columns(2)
with c1:
    st.button('上一张',on_click=nextImg,use_container_width=True)

with c2:
    st.button('下一张',on_click=nextImg,use_container_width=True)
