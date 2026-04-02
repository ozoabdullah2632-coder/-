import streamlit as st
import google.generativeai as genai
from PIL import Image

# إعداد المحرك بمفتاحك الخاص
genai.configure(api_key="AIzaSyCpD1KSY5vaHxxuGUulGKV98KJs1FqPeyo")
model = genai.GenerativeModel('gemini-1.5-flash')

# تصميم الواجهة
st.set_page_config(page_title="المعلم العبقري", page_icon="🎓")
st.title("🎓 منصة المعلم العبقري المجانية")
st.markdown("---")

query = st.text_input("اسأل المدرس أي سؤال أو ارفع صورة الدرس:")
file = st.file_uploader("ارفع صورة (اختياري):", type=['jpg', 'png', 'jpeg'])

if st.button("إرسال"):
    if query or file:
        with st.spinner("جاري التفكير..."):
            try:
                if file:
                    img = Image.open(file)
                    res = model.generate_content([query if query else "اشرح الصورة", img])
                else:
                    res = model.generate_content(query)
                st.success(res.text)
            except Exception as e:
                st.error("حدث خطأ، تأكد من الاتصال.")
