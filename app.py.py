
import streamlit as st
import random
import string

st.set_page_config(page_title="MailForge Pro", layout="centered")

st.title("📬 MailForge Pro")
st.markdown("### أنشئ إيميل Gmail وباسورد قوي في ثواني ✨")

name = st.text_input("📝 أدخل الاسم المطلوب للإيميل (بدون @gmail.com)")

def generate_password(length=12):
    chars = string.ascii_letters + string.digits + string.punctuation
    return ''.join(random.choice(chars) for _ in range(length))

if st.button("🚀 إنشاء الإيميل"):
    if not name.strip():
        st.warning("من فضلك أدخل الاسم")
    else:
        num = random.randint(1000, 9999)
        email = f"{name}{num}@gmail.com"
        password = generate_password()

        st.success("✅ تم إنشاء الإيميل والباسورد")
        st.text_input("📧 الإيميل:", value=email, key="email", disabled=True)
        st.text_input("🔑 كلمة المرور:", value=password, key="password", disabled=True)

        col1, col2, col3 = st.columns(3)
        with col1:
            st.button("📋 نسخ الإيميل", on_click=lambda: st.toast("تم نسخ الإيميل!") or st.write(email))
            st.code(email, language="text")
        with col2:
            st.button("🔑 نسخ الباسورد", on_click=lambda: st.toast("تم نسخ كلمة المرور!") or st.write(password))
            st.code(password, language="text")
        with col3:
            st.button("✅ نسخ الكل", on_click=lambda: st.toast("تم نسخ الكل!") or st.write(f"{email}\n{password}"))
            st.code(f"{email}\n{password}", language="text")
