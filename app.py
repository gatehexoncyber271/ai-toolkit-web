import streamlit as st
import requests

st.set_page_config(page_title="Gatehexon AI & Security Toolkit", page_icon="🛡️", layout="centered")

st.title("🛡️ Gatehexon AI & Security Toolkit")
st.write("কোডিং ছাড়াই এক ক্লিকে ভুয়া লিংক/স্ক্যাম যাচাই করুন এবং যেকোনো ওয়েবসাইটের বিজনেস কন্টাক্ট বের করুন।")

tab1, tab2 = st.tabs(["🔍 Scam & Phishing Detector", "🌐 Website Contact & Tech Extractor"])

with tab1:
    st.subheader("সন্দেহজনক লিংক বা মেসেজ যাচাই করুন")
    url_input = st.text_input("লিংক (URL) দিন:", placeholder="http://paypal-security-verify.xyz")
    msg_input = st.text_area("অথবা এসএমএস / ইমেইল লেখা পেস্ট করুন:", placeholder="Urgent: Your account is suspended. Verify OTP now.")
    
    if st.button("Scan Now (যাচাই করুন)", type="primary"):
        if not url_input and not msg_input:
            st.warning("অনুগ্রহ করে অন্তত একটি লিংক অথবা মেসেজ লিখুন।")
        else:
            with st.spinner("স্ক্যান করা হচ্ছে..."):
                try:
                    res = requests.post(
                        "https://onrender.com",
                        json={"url": url_input, "message_text": msg_input},
                        timeout=35
                    )
                    data = res.json()
                    score = data.get("risk_score_out_of_100", 0)
                    verdict = data.get("verdict", "")
                    
                    if score >= 60:
                        st.error(f"🚨 {verdict} | Risk Score: {score}/100")
                    elif score >= 25:
                        st.warning(f"⚠️ {verdict} | Risk Score: {score}/100")
                    else:
                        st.success(f"✅ {verdict} | Risk Score: {score}/100")
                        
                    st.write("**কারণসমূহ:**")
                    for r in data.get("threat_indicators", []):
                        st.write(f"- {r}")
                    st.info(f"💡 পরামর্শ: {data.get('advice', '')}")
                except Exception:
                    st.error("সার্ভারটি ঘুমন্ত অবস্থায় (Sleep mode) ছিল, দয়া করে ১০ সেকেন্ড পর আবার বাটনে চাপুন।")

with tab2:
    st.subheader("যেকোনো ওয়েবসাইটের ইমেইল, ফোন ও টেকনোলজি বের করুন")
    site_url = st.text_input("ওয়েবসাইট লিংক দিন:", placeholder="https://shopify.com")
    
    if st.button("Extract Data (তথ্য বের করুন)", type="primary"):
        if not site_url:
            st.warning("অনুগ্রহ করে একটি ওয়েবসাইট লিংক দিন।")
        else:
            with st.spinner("ওয়েবসাইট স্ক্যান করা হচ্ছে..."):
                try:
                    res = requests.post(
                        "https://onrender.com",
                        json={"url": site_url, "deep_scan": True},
                        timeout=40
                    )
                    data = res.json()
                    if data.get("status") == "success":
                        st.success(f"✅ স্ক্যান সম্পন্ন: {data.get('page_title')}")
                        st.write("**📧 ইমেইল:**", data.get("emails") or "পাওয়া যায়নি")
                        st.write("**📞 ফোন নম্বর:**", data.get("phones") or "পাওয়া যায়নি")
                        st.write("**⚙️ টেকনোলজি ও পিক্সেল:**", data.get("tech_stack_and_pixels") or "সাধারণ HTML")
                        st.write("**🔗 সোশ্যাল মিডিয়া:**", data.get("social_profiles"))
                    else:
                        st.error("ওয়েবসাইটটি স্ক্যান করা সম্ভব হয়নি।")
                except Exception:
                    st.error("সার্ভারটি ঘুমন্ত অবস্থায় (Sleep mode) ছিল, দয়া করে ১০ সেকেন্ড পর আবার বাটনে চাপুন।")

st.markdown("---")
st.caption("Powered by Gatehexon Cyber APIs | Developers can subscribe via RapidAPI: https://rapidapi.com")
