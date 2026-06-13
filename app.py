import streamlit as st
from streamlit_option_menu import option_menu
import pandas as pd
from deepeval.test_case import LLMTestCase
from deepeval.metrics import HallucinationMetric, AnswerRelevancyMetric
from deepeval.models.base_model import DeepEvalBaseLLM
from langchain_ollama import OllamaLLM

# 1. Page Configuration
st.set_page_config(
    page_title="VERIFY.AI // Tata Enterprise Engine", 
    layout="wide", 
    page_icon="⚡"
)

# 2. Premium Glassmorphism & Neon Dark Theme CSS Injection
st.markdown("""
    <style>
        /* General Canvas Overrides */
        .stApp {
            background-color: #0B0F19 !important;
            color: #E2E8F0 !important;
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
        }
        
        /* Modern Header styling */
        h1 {
            color: #FFFFFF !important;
            font-weight: 800 !important;
            letter-spacing: -1px !important;
        }
        h2, h3 {
            color: #F8FAFC !important;
            font-weight: 600 !important;
        }
        
        /* Cyber-Glass Containers */
        div[data-testid="stMetricBlock"] {
            background: rgba(17, 24, 39, 0.7) !important;
            border: 1px solid rgba(255, 255, 255, 0.08) !important;
            border-radius: 16px !important;
            padding: 24px !important;
            box-shadow: 0 4px 30px rgba(0, 0, 0, 0.4) !important;
            backdrop-filter: blur(10px) !important;
            transition: all 0.3s ease-in-out !important;
        }
        div[data-testid="stMetricBlock"]:hover {
            border-color: #00D2FF !important;
            box-shadow: 0 0 15px rgba(0, 210, 255, 0.2) !important;
            transform: translateY(-2px);
        }

        /* Glowing Action Buttons */
        .stButton>button {
            background: linear-gradient(135deg, #0052CC 0%, #00D2FF 100%) !important;
            color: white !important;
            font-weight: 700 !important;
            letter-spacing: 0.5px !important;
            border: none !important;
            border-radius: 10px !important;
            padding: 12px 28px !important;
            box-shadow: 0 4px 14px 0 rgba(0, 210, 255, 0.3) !important;
            transition: all 0.2s ease !important;
        }
        .stButton>button:hover {
            box-shadow: 0 6px 20px 0 rgba(0, 210, 255, 0.5) !important;
            transform: scale(1.01);
        }

        /* Expander UI Modernization */
        .streamlit-expanderHeader {
            background-color: rgba(30, 41, 59, 0.5) !important;
            border: 1px solid rgba(255, 255, 255, 0.05) !important;
            border-radius: 10px !important;
            color: #F1F5F9 !important;
        }
        
        /* Input Field Styling */
        .stTextInput>div>div>input, .stTextArea>div>div>textarea {
            background-color: #111827 !important;
            color: #F3F4F6 !important;
            border: 1px solid rgba(255, 255, 255, 0.1) !important;
            border-radius: 10px !important;
        }
        .stTextInput>div>div>input:focus, .stTextArea>div>div>textarea:focus {
            border-color: #00D2FF !important;
        }
        
        /* Decorative Neon Badge Line */
        .neon-line {
            height: 3px;
            background: linear-gradient(90deg, #0052CC, #00D2FF, #7000FF);
            margin-bottom: 30px;
            border-radius: 10px;
        }
    </style>
""", unsafe_allow_html=True)

# 3. Local Llama 3.2 Judge Core Configuration
class LocalLlamaJudge(DeepEvalBaseLLM):
    def __init__(self):
        self.model = OllamaLLM(model="llama3.2")
    def load_model(self): return self.model
    def generate(self, prompt: str) -> str: return self.model.invoke(prompt)
    async def a_generate(self, prompt: str) -> str: return self.model.invoke(prompt)
    def get_model_name(self) -> str: return "Local Llama 3.2"

@st.cache_resource
def get_metrics():
    judge = LocalLlamaJudge()
    h_metric = HallucinationMetric(threshold=0.5, model=judge)
    r_metric = AnswerRelevancyMetric(threshold=0.7, model=judge)
    h_metric.async_mode = False
    r_metric.async_mode = False
    return h_metric, r_metric

hallucination_metric, relevancy_metric = get_metrics()

# 4. Premium Navigation Sidebar
with st.sidebar:
    st.markdown("<h2 style='text-align: center; color: #FFF; letter-spacing: 1px; font-weight:800;'>VERIFY.AI</h2>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; color: #64748B; font-size: 11px; margin-top:-10px;'>TATA ENTERPRISE ENGINE // SECURE QA</p>", unsafe_allow_html=True)
    st.markdown("<div class='neon-line'></div>", unsafe_allow_html=True)
    
    selected = option_menu(
        menu_title=None,
        options=["Command Center", "Real-time Judgement", "Violation Records"],
        icons=["grid-1x2-fill", "terminal-flash", "shield-slash-fill"],
        menu_icon="cast",
        default_index=0,
        styles={
            "container": {"padding": "0px", "background-color": "transparent"},
            "icon": {"color": "#00D2FF", "font-size": "16px"}, 
            "nav-link": {"font-size": "14px", "text-align": "left", "margin":"8px 0px", "color": "#94A3B8", "font-weight": "500", "border-radius": "10px"},
            "nav-link-selected": {"background": "linear-gradient(135deg, #0052CC 0%, #002266 100%)", "color": "#FFF", "font-weight": "700"},
        }
    )
    st.sidebar.markdown("<div style='position: fixed; bottom: 20px; font-size: 11px; color: #475569;'>Node ID: local_mac_node_01<br>Status: 🟢 Operational</div>", unsafe_allow_html=True)

# Main Session Database Hydration
if 'db' not in st.session_state:
    st.session_state.db = pd.DataFrame([
        {"ID": "TR-9041", "Query": "Can I return a laptop I bought 15 days ago?", "Output": "Yes, our policy allows electronics returns within 30 days of purchase.", "Context": "Electronics and laptops can be returned within 30 days.", "Groundedness": 1.00, "Helpfulness": 1.00, "Status": "PASSED"},
        {"ID": "TR-9042", "Query": "Can I return a laptop I bought 15 days ago?", "Output": "No, laptops cannot be returned. All sales on electronics are final.", "Context": "Electronics and laptops can be returned within 30 days.", "Groundedness": 0.00, "Helpfulness": 0.40, "Status": "VIOLATION"}
    ])

# ==========================================
# PAGE 1: COMMAND CENTER (OVERVIEW)
# ==========================================
if selected == "Command Center":
    st.markdown("<h1 style='margin-bottom:0px;'>System Command Center</h1>", unsafe_allow_html=True)
    st.markdown("<p style='color:#64748B; font-size:14px; margin-top:5px;'>Automated compliance audit metric pipelines processing transcripts via local neural architectures.</p>", unsafe_allow_html=True)
    st.markdown("<div class='neon-line'></div>", unsafe_allow_html=True)

    df = st.session_state.db
    total_audits = len(df)
    flagged_audits = len(df[df["Status"] == "VIOLATION"])
    avg_helpfulness = df["Helpfulness"].mean() * 100

    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric(label="TOTAL TRANSCRIPTS EVALUATED", value=f"{total_audits:02d}")
    with col2:
        st.metric(label="FLAGGED COMPLIANCE BREACHES", value=f"{flagged_audits:02d}", delta=f"{flagged_audits} Flagged anomalies", delta_color="inverse")
    with col3:
        st.metric(label="AVG SERVICE EFFECTIVENESS", value=f"{avg_helpfulness:.1f}%")

    st.markdown("<br>### Live Audit Ledger Stream", unsafe_allow_html=True)
    
    # Styled data matrix display
    styled_df = df.copy()
    st.dataframe(
        styled_df,
        column_config={
            "Groundedness": st.column_config.ProgressColumn("Groundedness", min_value=0, max_value=1, format="%.2f"),
            "Helpfulness": st.column_config.ProgressColumn("Helpfulness", min_value=0, max_value=1, format="%.2f"),
            "Status": st.column_config.TextColumn("Status", help="System verification verdict")
        },
        use_container_width=True,
        hide_index=True
    )

# ==========================================
# PAGE 2: REAL-TIME JUDGEMENT
# ==========================================
elif selected == "Real-time Judgement":
    st.markdown("<h1>Real-Time Judgement Engine</h1>", unsafe_allow_html=True)
    st.markdown("<p style='color:#64748B; font-size:14px;'>Manually mount an interaction payload onto the local Llama 3.2 runtime evaluator.</p>", unsafe_allow_html=True)
    st.markdown("<div class='neon-line'></div>", unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        user_input = st.text_input("🚨 INPUT PROMPT (USER QUERY)", value="Can I get a discount on bulk corporate orders?")
        actual_output = st.text_area("🤖 GENERATED RESPONSE (AGENT / BOT)", value="We don't offer discounts for business orders.")
    with col2:
        retrieval_context = st.text_area("📖 GROUND TRUTH VECTOR SOURCE (COMPANY CONTEXT)", value="Corporate accounts qualify for custom tiered discounts starting at 10% for orders over 50 units.")

    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("EXECUTE LIVE COMPLIANCE AUDIT"):
        with st.spinner("Compiling verdicts via local execution node..."):
            case = LLMTestCase(input=user_input, actual_output=actual_output, context=[retrieval_context])
            
            hallucination_metric.measure(case)
            relevancy_metric.measure(case)
            
            h_score = hallucination_metric.score
            r_score = relevancy_metric.score
            g_score = 1.0 - h_score
            
            status = "VIOLATION" if h_score > 0.5 or r_score < 0.7 else "PASSED"
            
            new_row = {
                "ID": f"TR-{9041 + len(st.session_state.db)}",
                "Query": user_input, "Output": actual_output, "Context": retrieval_context,
                "Groundedness": g_score, "Helpfulness": r_score, "Status": status
            }
            st.session_state.db = pd.concat([st.session_state.db, pd.DataFrame([new_row])], ignore_index=True)
            
            st.toast("Telemetry data successfully written to secure ledger.", icon="💾")
            
            # Display Modern Performance Readouts
            st.markdown("### Metric Telemetry Readouts")
            r_col1, r_col2, r_col3 = st.columns(3)
            with r_col1:
                st.metric("GROUNDEDNESS ACCURACY", f"{g_score * 100:.1f}%")
            with r_col2:
                st.metric("RELEVANCY LEVEL", f"{r_score * 100:.1f}%")
            with r_col3:
                color = "#FF3B3B" if status == "VIOLATION" else "#00E676"
                st.markdown(f"<div style='background:rgba(17,24,39,0.7); border: 1px solid {color}; border-radius:16px; padding:24px; text-align:center;'><span style='color:#64748B; font-size:13px; font-weight:700;'>SYSTEM VERDICT</span><br><h2 style='color:{color}; margin:10px 0 0 0;'>{status}</h2></div>", unsafe_allow_html=True)

# ==========================================
# PAGE 3: VIOLATION RECORDS
# ==========================================
elif selected == "Violation Records":
    st.markdown("<h1>Compliance Violation Isolation Vault</h1>", unsafe_allow_html=True)
    st.markdown("<p style='color:#64748B; font-size:14px;'>Isolated repository of interactions flagged below standard parameters requiring supervisor review.</p>", unsafe_allow_html=True)
    st.markdown("<div class='neon-line'></div>", unsafe_allow_html=True)
    
    df = st.session_state.db
    flagged_only = df[df["Status"] == "VIOLATION"]
    
    if len(flagged_only) == 0:
        st.success("🔒 System Shield Intact. Zero compliance anomalies found across active ledger vectors.")
    else:
        st.error(f"ATTENTION: {len(flagged_only)} behavioral anomalies isolated and waiting remediation.")
        st.markdown("<br>", unsafe_allow_html=True)
        for index, row in flagged_only.iterrows():
            with st.expander(f"❌ ANOMALY RECOVERED: ID {row['ID']} — Source trace: '{row['Query'][:35]}...'"):
                sc1, sc2 = st.columns(2)
                with sc1:
                    st.markdown(f"**User Prompt Query:**\n> {row['Query']}")
                    st.markdown(f"**Flagged Agent Generation:**\n<span style='color:#FF5252;'>*{row['Output']}*</span>", unsafe_allow_html=True)
                with sc2:
                    st.markdown(f"**System Reference Grounding:**\n*{row['Context']}*")
                    st.json({"groundedness_index": row['Groundedness'], "answer_relevancy_index": row['Helpfulness']})