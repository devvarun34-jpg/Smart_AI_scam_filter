import streamlit as st
from model import train_model, predict
import time

# Page configuration
st.set_page_config(
    page_title="Smart Scam Filter",
    page_icon="🚨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for modern look
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }
    
    .main {
        background-color: #0e1117;
    }
    
    .stButton>button {
        width: 100%;
        border-radius: 12px;
        height: 3em;
        background: linear-gradient(90deg, #FF4B2B 0%, #FF416C 100%);
        color: white;
        font-weight: bold;
        border: none;
        transition: transform 0.2s ease;
    }
    
    .stButton>button:hover {
        transform: scale(1.02);
        background: linear-gradient(90deg, #FF416C 0%, #FF4B2B 100%);
    }
    
    .risk-card {
        padding: 20px;
        border-radius: 15px;
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        margin-bottom: 20px;
    }
    
    .safe-text { color: #00eb93; font-weight: bold; }
    .suspicious-text { color: #ffab00; font-weight: bold; }
    .scam-text { color: #ff4b2b; font-weight: bold; }
    
    /* Animation for the results */
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(10px); }
        to { opacity: 1; transform: translateY(0); }
    }
    .fade-in {
        animation: fadeIn 0.5s ease forwards;
    }
    </style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/2592/2592317.png", width=100)
    st.title("Settings & Info")
    st.markdown("---")
    st.info("This AI-powered filter detects phishing attempts and scams by analyzing linguistic patterns.")
    
    st.subheader("Try an Example")
    examples = {
        "Safe": "Hey, are we still meeting for coffee at 5?",
        "Suspicious": "Your account has a minor login issue. Please check it soon.",
        "Scam": "URGENT: Your bank account is BLOCKED. Click here to verify now: http://bit.ly/fake-bank"
    }
    selection = st.selectbox("Choose an example to test:", list(examples.keys()))
    if st.button("Load Example"):
        st.session_state.user_input = examples[selection]

# Main UI
st.title("🚨 Smart Scam Filter")
st.markdown("##### Detect potential scams in seconds using Deep Learning")

@st.cache_resource
def load_model():
    return train_model()

model = load_model()

# Initialize session state for input
if "user_input" not in st.session_state:
    st.session_state.user_input = ""

user_input = st.text_area("Paste your message below:", value=st.session_state.user_input, height=150, placeholder="Enter text here...")

if st.button("🚀 Analyze Message"):
    if not user_input.strip():
        st.error("Please enter a message to analyze.")
    else:
        with st.status("🔍 Analyzing linguistic patterns...", expanded=True) as status:
            st.write("Extracting behavioral features...")
            time.sleep(0.5)
            st.write("Running Deep Learning inference...")
            score, behavior = predict(model, user_input)
            time.sleep(0.5)
            status.update(label="Analysis Complete!", state="complete", expanded=False)

        # Result Logic
        if score > 0.8:
            level = "HIGH RISK SCAM"
            color_class = "scam-text"
            icon = "🚫"
        elif score > 0.5:
            level = "SUSPICIOUS"
            color_class = "suspicious-text"
            icon = "⚠️"
        else:
            level = "SAFE"
            color_class = "safe-text"
            icon = "✅"


        # Display Results in a nice layout
        st.markdown(f'<div class="risk-card fade-in">', unsafe_allow_html=True)
        
        c1, c2 = st.columns([1, 2])
        with c1:
            st.markdown(f"### {icon} {level}")
            st.markdown(f'<h1 class="{color_class}">{round(score*100, 1)}%</h1>', unsafe_allow_html=True)
            st.write("Risk Probability")
        
        with c2:
            st.progress(score)
            
            reasons = []
            if behavior[0]: reasons.append("🚨 **Urgency detected** (High-pressure words found)")
            if behavior[1]: reasons.append("🏦 **Authority reference** (Mentions of banks or institutions)")
            if behavior[2]: reasons.append("🖱️ **Action request** (Asking for clicks or updates)")
            if behavior[3]: reasons.append("💰 **Financial focus** (Mentions of money, transactions, or gifts)")
            if behavior[4]: reasons.append("🔗 **Link detected** (Contains URLs which are common in phishing)")
            if behavior[5]: reasons.append("🕵️ **Suspicious link** (Shortened URL detected)")


            if reasons:
                st.write("### Key Indicators:")
                for r in reasons:
                    st.markdown(r)
            else:
                st.write("### No immediate behavioral red flags found.")

        st.markdown('</div>', unsafe_allow_html=True)

        if level != "SAFE":
            st.warning("⚠️ **Security Tip:** Do NOT click any links, share OTPs, or provide personal details. This message matches known scam patterns.")
        else:
            st.success("✨ This message appears to be safe. However, always remain cautious with unknown senders.")