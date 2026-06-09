import streamlit as st

st.set_page_config(page_title="سامانه جامع اداری", layout="wide")

st.title("پنل هوشمند ثبت درخواست‌های اداری")

# لیست کامل فرم‌ها
forms = [
    "مرخصی", "مجوز و گزارش ماموریت", "مساعده", "دورکاری", 
    "مجوز اضافه کاری", "خدمات IT", "اعلام نیاز نیروی انسانی", 
    "اصلاح ورود و خروج", "تسهیم حقوق", "گزارش کار روزانه", 
    "اقدامات بدو ورود", "اقدامات بدو خروج", "پرسشنامه استخدامی"
]

# انتخاب فرم از منو
selected_form = st.sidebar.selectbox("فرم مورد نظر را انتخاب کنید:", forms)

st.header(f"ثبت {selected_form}")

# فرم اصلی
with st.form("dynamic_form"):
    col1, col2 = st.columns(2)
    with col1:
        name = st.text_input("نام و نام خانوادگی")
    with col2:
        unit = st.text_input("واحد سازمانی")
    
    description = st.text_area("توضیحات تکمیلی")
    
    submitted = st.form_submit_button("ارسال نهایی")

if submitted:
    st.success(f"درخواست '{selected_form}' برای واحد مربوطه ارسال شد.")
