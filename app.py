import streamlit as st
import requests

st.set_page_config(page_title="Gatehexon 5-in-1 AI & Security Toolkit", page_icon="🛡️", layout="wide")

st.title("🛡️ Gatehexon 5-in-1 AI, Security & Developer Toolkit")
st.write("একই জায়গায় ৫টি শক্তিশালী টুল টেস্ট করুন—কোনো কোডিং ছাড়াই!")

HOST_SCAM = "scam-shield-api-10z4" + ".onrender.com"
HOST_EXTRACT = "smart-extractor-api" + ".onrender.com"
HOST_DEBUG = "smart-debugger-api" + ".onrender.com"
HOST_SHIELD = "aishield-api-na5b" + ".onrender.com"
HOST_ROBO = "robovision-api" + ".onrender.com"

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "1️⃣ Scam Detector",
    "2️⃣ Lead & Tech Extractor",
    "3️⃣ Code Auto-Fixer",
    "4️⃣ AIShield LLM Optimizer",
    "5️⃣ RoboVision Kinematics"
])

with tab1:
    st.subheader("🔍 ভুয়া লিংক ও স্ক্যাম মেসেজ যাচাই করুন")
    u = st.text_input("লিংক (URL):", placeholder="http://paypal-security-verify.xyz")
    m = st.text_area("এসএমএস বা ইমেইল টেক্সট:", placeholder="Urgent: Your account is suspended. Verify OTP.")
    if st.button("Scan Now", type="primary"):
        with st.spinner("স্ক্যান হচ্ছে..."):
            res = requests.post(f"https://{HOST_SCAM}/scan-threat", json={"url": u, "message_text": m}, timeout=35).json()
            st.json(res)

with tab2:
    st.subheader("🌐 ওয়েবসাইটের ইমেইল, ফোন ও টেক-স্ট্যাক বের করুন")
    site = st.text_input("ওয়েবসাইট লিংক:", placeholder="https://shopify.com")
    if st.button("Extract Leads & Tech", type="primary"):
        with st.spinner("তথ্য বের করা হচ্ছে..."):
            res = requests.post(f"https://{HOST_EXTRACT}/extract", json={"url": site, "deep_scan": True}, timeout=40).json()
            st.json(res)

with tab3:
    st.subheader("🐞 পাইথন বা কোডের এরর ঠিক করুন")
    err = st.text_area("এরর লগ পেস্ট করুন:", value='File "app.py", line 12\nIndentationError: expected an indented block')
    if st.button("Analyze & Fix Error", type="primary"):
        with st.spinner("সমাধান খোঁজা হচ্ছে..."):
            res = requests.post(f"https://{HOST_DEBUG}/fix-error", json={"error_log": err, "language": "python"}, timeout=35).json()
            st.json(res)

with tab4:
    st.subheader("⚡ AI প্রম্পট খরচ কমান ও PII ডাটা মাস্ক করুন")
    txt = st.text_area("AI প্রম্পট লিখুন:", value="Please kindly summarize this for me: Contact John at john@example.com or 555-123-4567.")
    if st.button("Optimize & Mask PII", type="primary"):
        with st.spinner("প্রসেস হচ্ছে..."):
            res = requests.post(f"https://{HOST_SHIELD}/optimize", json={"prompt": txt, "mask_pii": True}, timeout=35).json()
            st.json(res)

with tab5:
    st.subheader("🤖 রোবোটিক্স ফরওয়ার্ড কাইনেম্যাটিক্স ক্যালকুলেটর")
    l1 = st.number_input("Link 1 Length (L1):", value=1.0)
    l2 = st.number_input("Link 2 Length (L2):", value=1.0)
    t1 = st.number_input("Angle 1 (Degrees):", value=45.0)
    t2 = st.number_input("Angle 2 (Degrees):", value=45.0)
    if st.button("Calculate Position", type="primary"):
        with st.spinner("হিসাব করা হচ্ছে..."):
            res = requests.post(f"https://{HOST_ROBO}/forward-kinematics", json={"l1": l1, "l2": l2, "theta1": t1, "theta2": t2}, timeout=35).json()
            st.json(res)

st.markdown("---")
st.info("💻 ডেভেলপাররা এই ৫টি টুলের API সাবস্ক্রাইব করতে ভিজিট করুন: https://rapidapi.com")
