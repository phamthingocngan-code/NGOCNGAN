luong = float(input("Thu nhập tính thuế: "))

if luong <= 5000000:
    thue = luong * 0.05
else:
    thue = luong * 0.1

print("Thuế phải nộp:", thue)
import streamlit as st

st.title("Ứng dụng đầu tiên")

name = st.text_input("Tên của bạn")

if st.button("Chào"):
    st.write(f"Xin chào {name}!")
