import streamlit as st
from streamlit_cookies_controller import CookieController
import urllib.parse
from datetime import datetime

# دیاریکردنی ناونیشانی پەڕەکە
st.set_page_config(page_title="Talab_Go", page_icon="📦")

# دروستکردنی کۆنترۆڵەری کوکی تەنها بۆ بەشی ناو
controller = CookieController()

st.title("بەخێربێن بۆ Talab_Go 👋")

# بەشی یەکەم: ناوی بەکارهێنەر (بە کوکی)
user_input = st.text_input("ناو بنووسە:", key="name_input")
if st.button("پاشەکەوتکردنی ناو", key="save_name_btn"):
    if user_input:
        controller.set("user_name", user_input)
        st.success("ناو پاشەکەوتکرا!")

# خوێندنەوەی کوکی
saved_name = controller.get("user_name")
if saved_name:
    st.info(f"بەخێربێیتەوە، {saved_name}")

if st.button("سڕینەوەی ناوی پاشەکەوتکراو", key="delete_name_btn"):
    controller.remove("user_name")
    st.rerun()

st.write("---")

# ڕێکخستنی ئەپ
st.set_page_config(page_title="Talab Go", layout="centered")
controller = CookieController()
ژمارەی_تۆ = "9647830365425"

if "basket" not in st.session_state:
    st.session_state.basket = []

# CSS
st.markdown("""
    <style>
    .stApp { background-color: #0f172a; }
    .glass-card { background: rgba(30, 41, 59, 0.7); padding: 15px; border-radius: 15px; border: 1px solid #334155; margin-bottom: 10px; color: white; display: flex; justify-content: space-between; align-items: center; }
    .whatsapp-btn { background: #22c55e; color: white !important; padding: 15px; border-radius: 10px; text-align: center; font-weight: bold; text-decoration: none !important; display: block; }
    </style>
""", unsafe_allow_html=True)

st.markdown("<h1 style='text-align:center; color:#38bdf8;'>📦 Talab Go</h1>", unsafe_allow_html=True)

ناوی_شۆپ = controller.get('saved_shop_name')
مۆبایل_شۆپ = controller.get('saved_phone')

if not ناوی_شۆپ:
    ناوی_نوێ = st.text_input("ناوی شوێن:")
    مۆبایلی_نوێ = st.text_input("ژمارەی مۆبایل:")
    if st.button("تۆمارکردن"):
        controller.set('saved_shop_name', ناوی_نوێ)
        controller.set('saved_phone', مۆبایلی_نوێ)
        st.rerun()
else:
    st.markdown(f"### 🏢 {ناوی_شۆپ} | 📱 {مۆبایل_شۆپ}")
    
    with st.form("add_item_form", clear_on_submit=True):
        بەرهەم = st.selectbox("بەرهەم:", ["تەماتە 🍅", "مۆز 🍌", "خەیار 🥒", "پیاز 🧅"])
        یەکە = st.radio("یەکە:", ["کیلۆ ⚖️", "کارتۆن 📦"], horizontal=True)
        بڕ = st.number_input("بڕ:", min_value=1, value=1)
        تێبینی = st.text_input("تێبینی:")
        submit = st.form_submit_button("زیادکردن بۆ سەبەتە")
        
        if submit:
            st.session_state.basket.append({"item": بەرهەم, "qty": بڕ, "unit": یەکە, "note": تێبینی})

    st.markdown("---")
    st.markdown("### 🚚 شێوازی گەیاندن")
    # بەکارهێنانی Text Input بۆ ئەوەی کێشەی کات نەمێنێت
    کات_input = st.text_input("کاتی ئامادەبوون (نموونە: 08:00):", value="08:00")
    گەیاندن = st.radio("شێوازی وەرگرتن:", ["خۆم دێم 🚶", "شوفێر بۆم بێنێت 🚚"])

    if st.session_state.basket:
        st.markdown("### 🛒 سەبەتەکەت")
        for i, item in enumerate(st.session_state.basket):
            col1, col2 = st.columns([0.8, 0.2])
            with col1:
                st.markdown(f"<div class='glass-card'>{i+1}. {item['item']} | بڕ: {item['qty']} {item['unit']} | {item['note']}</div>", unsafe_allow_html=True)
            with col2:
                if st.button("❌", key=f"del_{i}"):
                    st.session_state.basket.pop(i)
                    st.rerun()
        
        # دەقی نامە
        دەقی_نامە = f"📦 لیستی داواکاری گشتی لە ئەپی تەڵەب گۆ\n\n👤 زانیاری کڕیار:\n• ناوی شوێن: {ناوی_شۆپ}\n• مۆبایل: {مۆبایل_شۆپ}\n\n🛒 بابەتە داواکراوەکان:\n"
        
        for i, it in enumerate(st.session_state.basket, 1):
            دەقی_نامە += f"{i}. {it['item']} | بڕ: {it['qty']} {it['unit']} | تێبینی: {it['note']}\n"
        
        دەقی_نامە += f"\n⏰ کاتی ئامادەبوون: {کات_input}\n📍 شێوازی گەیاندن: {گەیاندن}"
        
        بەستەر = f"https://wa.me/{ژمارەی_تۆ}?text={urllib.parse.quote(دەقی_نامە)}"
        st.markdown(f"<a href='{بەستەر}' class='whatsapp-btn' target='_blank'>ناردنی داواکاری بۆ واتسئەپ 🟢</a>", unsafe_allow_html=True)

    if st.button("🔄 پاککردنەوەی هەموو"):
        st.session_state.basket = []
        st.rerun()