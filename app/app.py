import streamlit as st
from crag_engine import CRAGEngine

# ==========================================
# PAGE CONFIG
# ==========================================

st.set_page_config(
    page_title="Sales Coach AI",
    page_icon="🎧",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# SESSION STATE
# ==========================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "history" not in st.session_state:
    st.session_state.history = []

# ==========================================
# DARK THEME ONLY
# ==========================================

BG = "#080b14"
CARD = "#131722"
TEXT = "#ffffff"
SUBTEXT = "#b8c1d1"
SIDEBAR = "#10141f"

# ==========================================
# ENGINE
# ==========================================

@st.cache_resource
def load_engine():
    return CRAGEngine()

engine = load_engine()

# ==========================================
# CSS
# ==========================================

st.markdown(f"""
<style>

.stApp {{
    background-color:{BG};
}}

section[data-testid="stSidebar"] {{
    background-color:{SIDEBAR};
}}

.hero {{
    background: linear-gradient(
        135deg,
        #1db954,
        #7c3aed,
        #ec4899,
        #f97316
    );

    padding:50px;
    border-radius:30px;
    margin-bottom:30px;
}}

.hero-title {{
    font-size:64px;
    font-weight:800;
    color:white;
}}

.hero-subtitle {{
    font-size:22px;
    color:white;
}}

</style>
""", unsafe_allow_html=True)

# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.title("🎧 Sales Coach AI")

    st.divider()

    st.metric("📚 Pages", "157")
    st.metric("🧩 Chunks", "1115")
    st.metric("🤖 Model", "Qwen 2.5")
    st.metric("⚡ Retrieval", "FAISS")

    st.divider()

    st.subheader("Recent Questions")

    for q in reversed(st.session_state.history[-5:]):
        st.write("•", q)

# ==========================================
# HERO
# ==========================================

st.markdown("""
<div class="hero">

<div class="hero-title">
🎧 Sales Coach AI
</div>

<div class="hero-subtitle">
Your Personal AI Sales Mentor
</div>

<br>

📚 Built from The Sales Game<br>
🧩 1115 Knowledge Chunks Indexed<br>
⚡ CRAG + FAISS + Qwen Powered<br>
🌐 Intelligent Web Fallback Enabled

</div>
""", unsafe_allow_html=True)

# ==========================================
# DASHBOARD
# ==========================================

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Questions Asked", len(st.session_state.history))

with col2:
    st.metric("Pages", 157)

with col3:
    st.metric("Chunks", 1115)

with col4:
    st.metric("Model", "Qwen")

st.divider()

# ==========================================
# SALES WRAPPED
# ==========================================

st.subheader("🎧 Your Sales Wrapped")

w1, w2, w3 = st.columns(3)

with w1:
    st.info(f"Questions Asked: {len(st.session_state.history)}")

with w2:
    st.info("Knowledge Base: 157 Pages")

with w3:
    st.info("Model: Qwen 2.5")

st.divider()

# ==========================================
# CHAT HISTORY
# ==========================================

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ==========================================
# CHAT INPUT
# ==========================================

prompt = st.chat_input(
    "Ask anything about sales..."
)

if prompt:

    st.session_state.history.append(prompt)

    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):

        with st.spinner("🧠 Thinking..."):

            result = engine.ask(prompt)

            answer = result["answer"]

            st.markdown(answer)

            st.markdown("### 📚 Sources")

            if result.get("citations"):

                cols = st.columns(
                    min(len(result["citations"]), 4)
                )

                for i, source in enumerate(result["citations"]):

                    cols[i % 4].success(source)

            if result["source_type"] == "PDF":

                st.success(
                    "🟢 Local Knowledge Used"
                )

            else:

                st.warning(
                    "🟠 Web Enhanced Response"
                )

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )

st.divider()

st.caption(
    "🎧 Sales Coach AI • Powered by CRAG + FAISS + Qwen"
)