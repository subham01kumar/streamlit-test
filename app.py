import streamlit as st
import time

# 1. Page Configuration
st.set_page_config(page_title="System Check", page_icon="✅")

# 2. Define a modal function (requires Streamlit 1.34+)
@st.dialog("System Notification")
def show_modal():
    st.write("✅ **Success!** Python code is working perfectly.")
    st.write("This is a modal dialog running in Streamlit.")
    if st.button("Close"):
        st.rerun()

# 3. Main Layout
st.title("Streamlit Dashboard")
st.write("Click the button below to test the Python backend.")

# 4. Interactive Button
if st.button("Run System Check", type="primary"):
    with st.spinner("Checking system..."):
        time.sleep(1)  # Fake processing delay for effect
        show_modal()   # Trigger the modal

# 5. Sidebar info
with st.sidebar:
    st.header("Debug Info")
    st.code("Status: Online\nOS: Windows", language="yaml")