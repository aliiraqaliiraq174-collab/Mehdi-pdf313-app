import streamlit as st
import PyPDF2

# إضافة كود CSS لتنسيق الخطوط والعرض
st.markdown("""
    <style>
    .main { text-align: right; direction: rtl; }
    p, div, input { font-family: 'Cairo', sans-serif; font-size: 18px !important; }
    </style>
    """, unsafe_allow_status=True)

st.title("📚 مكتبة البحث الذكية")
st.write("ارفع ملفاتك وابحث بداخلها بكل سهولة")

uploaded_file = st.file_uploader("اختر ملف PDF", type="pdf")

if uploaded_file:
    reader = PyPDF2.PdfReader(uploaded_file)
    content = ""
    for page in reader.pages:
        content += page.extract_text()
    
    query = st.text_input("اكتب كلمة البحث هنا:")
    
    if query:
        if query.lower() in content.lower():
            count = content.lower().count(query.lower())
            st.success(f"تم العثور على '{query}' ( {count} ) مرة.")
        else:
            st.warning("الكلمة غير موجودة.")
