from deep_translator import GoogleTranslator
from langdetect import detect
import streamlit as st

st.set_page_config(page_title="AI Translator", page_icon="🌐", layout="centered")

LANGUAGES = {
    "Afrikaans": "af", "Albanian": "sq", "Arabic": "ar",
    "Bengali": "bn", "Bulgarian": "bg", "Chinese (Simplified)": "zh-CN",
    "Chinese (Traditional)": "zh-TW", "Croatian": "hr", "Czech": "cs",
    "Danish": "da", "Dutch": "nl", "English": "en", "Finnish": "fi",
    "French": "fr", "German": "de", "Greek": "el", "Gujarati": "gu",
    "Hebrew": "he", "Hindi": "hi", "Hungarian": "hu", "Indonesian": "id",
    "Italian": "it", "Japanese": "ja", "Kannada": "kn", "Korean": "ko",
    "Malay": "ms", "Malayalam": "ml", "Marathi": "mr", "Nepali": "ne",
    "Norwegian": "no", "Persian": "fa", "Polish": "pl", "Portuguese": "pt",
    "Punjabi": "pa", "Romanian": "ro", "Russian": "ru", "Serbian": "sr",
    "Sinhala": "si", "Slovak": "sk", "Spanish": "es", "Swahili": "sw",
    "Swedish": "sv", "Tamil": "ta", "Telugu": "te", "Thai": "th",
    "Turkish": "tr", "Ukrainian": "uk", "Urdu": "ur", "Vietnamese": "vi"
}

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700;800&display=swap');
    * { font-family: 'Poppins', sans-serif; }
    .stApp {
        background: linear-gradient(-45deg, #0a0a2e, #1a1a4e, #0d1b4b, #0a0a2e);
        background-size: 400% 400%;
        animation: gradientBG 10s ease infinite;
    }
    @keyframes gradientBG {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    .hero {
        text-align: center;
        padding: 40px 20px 20px 20px;
        animation: fadeInDown 1s ease;
    }
    @keyframes fadeInDown {
        from { opacity: 0; transform: translateY(-30px); }
        to { opacity: 1; transform: translateY(0); }
    }
    .hero h1 {
        font-size: 3.5em;
        font-weight: 800;
        background: linear-gradient(90deg, #60a5fa, #34d399, #f472b6);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        background-size: 200% auto;
        animation: shimmer 3s infinite;
    }
    @keyframes shimmer {
        0% { background-position: 0% center; }
        50% { background-position: 100% center; }
        100% { background-position: 0% center; }
    }
    .badge {
        display: inline-block;
        background: linear-gradient(135deg, #60a5fa, #34d399);
        color: white;
        padding: 5px 18px;
        border-radius: 50px;
        font-size: 0.85em;
        font-weight: 600;
        margin-bottom: 20px;
        animation: pulse 2s infinite;
    }
    @keyframes pulse {
        0% { box-shadow: 0 0 0 0 rgba(96,165,250,0.5); }
        70% { box-shadow: 0 0 0 12px rgba(96,165,250,0); }
        100% { box-shadow: 0 0 0 0 rgba(96,165,250,0); }
    }
    .card {
        background: rgba(255,255,255,0.05);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255,255,255,0.1);
        border-radius: 20px;
        padding: 30px;
        margin: 15px 0;
    }
    .stTextArea textarea {
        background: rgba(255,255,255,0.07) !important;
        border: 2px solid rgba(96,165,250,0.3) !important;
        border-radius: 15px !important;
        color: white !important;
        font-family: 'Poppins', sans-serif !important;
        font-size: 1em !important;
        transition: all 0.3s ease !important;
    }
    .stTextArea textarea:focus {
        border-color: #60a5fa !important;
        box-shadow: 0 0 20px rgba(96,165,250,0.3) !important;
    }
    .stButton button {
        background: linear-gradient(135deg, #60a5fa, #34d399) !important;
        color: white !important;
        border: none !important;
        border-radius: 50px !important;
        padding: 15px 50px !important;
        font-size: 1.1em !important;
        font-weight: 600 !important;
        font-family: 'Poppins', sans-serif !important;
        width: 100% !important;
        transition: all 0.3s ease !important;
        letter-spacing: 1px !important;
    }
    .stButton button:hover {
        transform: translateY(-3px) !important;
        box-shadow: 0 15px 35px rgba(96,165,250,0.4) !important;
    }
    .stats-row {
        display: flex;
        gap: 15px;
        margin: 20px 0;
    }
    .stat-box {
        flex: 1;
        background: rgba(255,255,255,0.05);
        border: 1px solid rgba(255,255,255,0.1);
        border-radius: 15px;
        padding: 20px;
        text-align: center;
    }
    .stat-number {
        font-size: 2em;
        font-weight: 800;
        background: linear-gradient(90deg, #60a5fa, #34d399);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    .stat-label { color: #94a3b8; font-size: 0.8em; margin-top: 5px; }
    .footer {
        text-align: center;
        padding: 30px;
        color: #475569;
        font-size: 0.85em;
    }
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    .stSelectbox label, .stTextArea label { color: #94a3b8 !important; }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
    <div class="badge">🌍 Powered by Google AI</div>
    <h1>🌐 AI Translator</h1>
    <p style="color:#94a3b8; font-size:1.1em;">Break language barriers with Artificial Intelligence</p>
    <p style="color:#60a5fa; font-size:0.9em; font-weight:600;">Built by Akshat Anand &nbsp;|&nbsp; Pinnacle Labs Intern 2026</p>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="card">', unsafe_allow_html=True)
user_input = st.text_area("✍️ Enter text to translate:", height=150,
    placeholder="Type anything here in any language...")
target_lang_name = st.selectbox("🌍 Select Target Language:", 
    list(LANGUAGES.keys()), 
    index=list(LANGUAGES.keys()).index("Hindi"))
st.markdown('</div>', unsafe_allow_html=True)

col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    clicked = st.button("🌐 Translate Now")

if clicked:
    if user_input.strip() == "":
        st.markdown("""
        <div style="text-align:center; color:#f87171; padding:20px;
        background:rgba(239,68,68,0.1); border-radius:15px; margin-top:20px;">
            ⚠️ Please enter some text first!
        </div>
        """, unsafe_allow_html=True)
    else:
        try:
            detected_code = detect(user_input)
            detected_name = next(
                (k for k, v in LANGUAGES.items() if v == detected_code), 
                detected_code.upper()
            )
            target_code = LANGUAGES[target_lang_name]
            translated = GoogleTranslator(
                source='auto',
                target=target_code
            ).translate(user_input)

            st.markdown(f"""
            <div class="stats-row">
                <div class="stat-box">
                    <div class="stat-number">{len(user_input)}</div>
                    <div class="stat-label">Characters</div>
                </div>
                <div class="stat-box">
                    <div class="stat-number">{len(user_input.split())}</div>
                    <div class="stat-label">Words</div>
                </div>
                <div class="stat-box">
                    <div class="stat-number">50+</div>
                    <div class="stat-label">Languages</div>
                </div>
            </div>
            <div style="background:rgba(96,165,250,0.1); border:1px solid rgba(96,165,250,0.3);
            border-radius:15px; padding:15px 20px; margin:10px 0;">
                🔍 <span style="color:#94a3b8;">Detected:</span>
                <span style="color:#60a5fa; font-weight:600;"> {detected_name}</span>
                &nbsp;→&nbsp;
                <span style="color:#34d399; font-weight:600;">{target_lang_name}</span>
            </div>
            <div style="background:rgba(96,165,250,0.1); border:1px solid rgba(96,165,250,0.3);
            border-radius:20px; padding:25px; margin:15px 0;">
                <div style="color:#60a5fa; font-size:0.85em; font-weight:600;
                letter-spacing:2px; text-transform:uppercase; margin-bottom:10px;">
                    📝 Original Text
                </div>
                <div style="color:white; font-size:1.1em; line-height:1.7;">{user_input}</div>
            </div>
            <div style="background:rgba(52,211,153,0.1); border:1px solid rgba(52,211,153,0.3);
            border-radius:20px; padding:25px; margin:15px 0;">
                <div style="color:#34d399; font-size:0.85em; font-weight:600;
                letter-spacing:2px; text-transform:uppercase; margin-bottom:10px;">
                    ✅ Translated to {target_lang_name}
                </div>
                <div style="color:white; font-size:1.2em; line-height:1.7; font-weight:500;">
                    {translated}
                </div>
            </div>
            """, unsafe_allow_html=True)

            st.text_area("📋 Copy Translation:", value=translated, height=100)

        except Exception as e:
            st.markdown("""
            <div style="text-align:center; color:#f87171; padding:20px;
            background:rgba(239,68,68,0.1); border-radius:15px; margin-top:20px;">
                ⚠️ Translation failed. Please check your internet connection!
            </div>
            """, unsafe_allow_html=True)

st.markdown("""
<div class="footer">
    Built with 🐍 Python & 🌍 Google Translate AI &nbsp;|&nbsp; Pinnacle Labs Internship 2026<br>
    <span style="color:#60a5fa;">Artificial Intelligence Project</span>
</div>
""", unsafe_allow_html=True)