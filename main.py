import streamlit as st

st.title('Streamlit app')

home_page = st.Page(
    page = 'views\home.py',
    title = 'HOME',
    #icon = ':material\thumb_up:'
)

profile_page = st.Page(
    page = 'views\profile.py',
    title = 'Profile',
    #icon = ':material\user:',
    default = True  
)

contact_page = st.Page(
    page = 'views\contact.py',
    title = 'Contact',
   # icon = ':material\user:',
)

nb = st.navigation(
    {
        'info':[home_page,profile_page],
        'connect':[contact_page]
    }
)

st.logo('assets\logo.jpeg')
st.sidebar.text("made by kartik")
nb.run()