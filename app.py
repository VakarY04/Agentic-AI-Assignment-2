"""
Streamlit UI for the Autonomous Research Agent
Run with: streamlit run app.py
"""

import streamlit as st
import os
import time
from datetime import datetime
from agent import run_research_agent

# ── Page config ─────────────────────────────
st.set_page_config(
    page_title="AI Research Agent",
    page_icon="🔬",
    layout="wide",
)

# ── Custom CSS ───────────────────────────────
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;600;700&display=swap');
    body { font-family: 'Space Grotesk', sans-serif; }
    .main-title {
        font-size: 2.8rem; font-weight: 700;
        background: linear-gradient(135deg, #6366f1, #8b5cf6, #06b6d4);
        -webkit-background-clip: text; -webkit-text-fill-color: transparent;
        margin-bottom: 0;
    }
    .subtitle { color: #94a3b8; margin-top: 0; }
    .report-box {
        background: #0f172a; border: 1px solid #334155;
        border-radius: 12px; padding: 2rem; color: #e2e8f0;
        font-family: 'Space Grotesk', sans-serif; line-height: 1.7;
    }
    .stButton>button {
        background: linear-gradient(135deg, #6366f1, #8b5cf6) !important;
        color: white !important; border: none !important;
        border-radius: 8px !important; padding: 0.6rem 2rem !important;
        font-weight: 600 !important; font-size: 1rem !important;
    }
</style>
""", unsafe_allow_html=True)

# ── Header ───────────────────────────────────
st.markdown('<h1 class="main-title">🔬 Autonomous Research Agent</h1>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Powered by LangChain · Groq (LLaMA 3) · DuckDuckGo · Wikipedia</p>', unsafe_allow_html=True)
st.markdown("---")

# ── Sidebar ──────────────────────────────────
with st.sidebar:
    st.header("⚙️ Configuration")
    api_key = st.text_input("Groq API Key", type="password", placeholder="gsk_...")
    if api_key:
        os.environ["GROQ_API_KEY"] = api_key

    st.markdown("---")
    st.markdown("**🛠 Tools Used**")
    st.markdown("- 🌐 DuckDuckGo Web Search")
    st.markdown("- 📚 Wikipedia Knowledge Base")
    st.markdown("- 🤖 Groq LLaMA 3 (70B)")
    st.markdown("---")
    st.markdown("**📋 Report Sections**")
    st.markdown("- Cover Page\n- Introduction\n- Key Findings\n- Challenges\n- Future Scope\n- Conclusion")

# ── Main Input ───────────────────────────────
col1, col2 = st.columns([4, 1])
with col1:
    topic = st.text_input(
        "Research Topic",
        placeholder="e.g. Impact of AI in Healthcare",
        label_visibility="collapsed",
    )
with col2:
    run_btn = st.button("🚀 Research", use_container_width=True)

# Example topics
st.markdown("**💡 Try:** " + " · ".join([
    "`Impact of AI in Healthcare`",
    "`Quantum Computing`",
    "`Climate Change Solutions`",
    "`Blockchain in Finance`",
]))

# ── Run Agent ────────────────────────────────
if run_btn:
    if not topic:
        st.warning("Please enter a research topic.")
    elif not os.getenv("GROQ_API_KEY"):
        st.error("Please enter your Groq API key in the sidebar.")
    else:
        with st.spinner(f"🔍 Researching **{topic}** — this may take 1-2 minutes..."):
            progress = st.progress(0, text="Initializing agent...")
            time.sleep(0.5)
            progress.progress(20, text="Searching the web...")

            try:
                report = run_research_agent(topic)
                progress.progress(100, text="Report ready!")
                time.sleep(0.3)
                progress.empty()

                st.success("✅ Research complete!")

                # Download button
                filename = f"report_{topic[:30].replace(' ', '_').lower()}.md"
                st.download_button(
                    label="⬇️ Download Report (.md)",
                    data=report,
                    file_name=filename,
                    mime="text/markdown",
                )

                # Display report
                st.markdown("---")
                st.markdown("### 📄 Generated Report")
                st.markdown(report)

            except Exception as e:
                progress.empty()
                st.error(f"Error: {str(e)}")
                st.info("Make sure your Groq API key is valid and you have internet access.")
