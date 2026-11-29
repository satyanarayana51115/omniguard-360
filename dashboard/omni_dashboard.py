import asyncio
import html
import sys
from pathlib import Path
import streamlit as st

# Ensure root folder is importable when running via streamlit
ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from auditor.omni_engine import run_omniguard_audit

# Windows asyncio policy fix for Playwright inside Streamlit
if sys.platform.startswith("win"):
    asyncio.set_event_loop_policy(asyncio.WindowsProactorEventLoopPolicy())

st.set_page_config(
    page_title="OmniGuard 360° Sentinel",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# High-Contrast Mobile-First Styling (Large Readable Fonts + Compact Vertical Spacing)
st.markdown(
    """
    <style>
        .stApp {
            background-color: #000000;
            color: #FFFFFF;
        }
        header[data-testid="stHeader"] {
            background-color: rgba(0,0,0,0) !important;
        }
        .block-container {
            padding-top: 1.8rem !important;
            padding-bottom: 0.8rem !important;
            max-width: 1240px;
        }
        h1, h2, h3, label {
            color: #FFFFFF !important;
        }
        .main-title {
            font-size: 2.3rem;
            font-weight: 900;
            color: #00FF66 !important;
            margin-bottom: 0.15rem;
            letter-spacing: 0.8px;
            line-height: 1.2;
            text-align: center;
        }
        .sub-title {
            font-size: 1rem;
            color: #CCCCCC !important;
            margin-bottom: 0.8rem;
            text-align: center;
        }
        .score-box-pass {
            background-color: #002b11;
            border: 2px solid #00FF66;
            border-radius: 10px;
            padding: 10px;
            text-align: center;
        }
        .score-box-fail {
            background-color: #2b0000;
            border: 2px solid #FF3333;
            border-radius: 10px;
            padding: 10px;
            text-align: center;
        }
        .pillar-header {
            font-size: 1.58rem;
            font-weight: 800;
            color: #FFFFFF;
            margin-top: 0.3rem;
            margin-bottom: 1.6rem;
            padding-bottom: 0.4rem;
            border-bottom: 2px solid #333333;
            white-space: nowrap;
        }
        .issue-card-err {
            background-color: #260a0a;
            border-left: 5px solid #FF3333;
            border-radius: 6px;
            padding: 12px 14px;
            margin-bottom: 15px;
            font-size: 1.05rem;
            font-weight: 600;
            color: #FFD6D6;
            line-height: 1.4;
        }
        .issue-card-warn {
            background-color: #262005;
            border-left: 5px solid #FFD700;
            border-radius: 6px;
            padding: 12px 14px;
            margin-bottom: 15px;
            font-size: 1.05rem;
            font-weight: 600;
            color: #FFF5C0;
            line-height: 1.4;
        }
        .issue-card-pass {
            background-color: #052611;
            border-left: 5px solid #00FF66;
            border-radius: 8px;
            padding: 18px 16px;
            min-height: 110px;
            display: flex;
            align-items: center;
            font-size: 1.12rem;
            font-weight: 700;
            color: #B2FFCC;
            line-height: 1.45;
        }
        .stButton > button {
            background-color: #004D26 !important;
            border-radius: 8px !important;
            border: 2px solid #FFD700 !important;
            padding: 0.45rem 1.4rem !important;
            width: 100% !important;
        }
        .stButton > button p, .stButton > button span, .stButton > button div {
            color: #FFD700 !important;
            font-weight: 800 !important;
            font-size: 0.98rem !important;
            letter-spacing: 0.5px;
        }
        hr {
            margin: 0.6rem 0 !important;
            border-color: #222222 !important;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown('<div class="main-title">🛡️ OMNIGUARD 360° SENTINEL</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="sub-title">Zero-LLM Unified Auditor: Functional Health • Keyboard Navigation • Screen-Reader Semantics</div>',
    unsafe_allow_html=True,
)

# Centered URL selector + Centered Action Button
_, center_col, _ = st.columns([1.5, 3, 1.5])
with center_col:
    preset = st.selectbox(
        "Select Target Preset or Enter Custom URL:",
        [
            "http://127.0.0.1:8000/broken-portal",
            "http://127.0.0.1:8000/compliant-portal",
            "Custom URL...",
        ],
    )
    if preset == "Custom URL...":
        target_url = st.text_input("Enter Target URL:", value="https://example.com")
    else:
        target_url = preset

    _, btn_col, _ = st.columns([1, 2, 1])
    with btn_col:
        run_clicked = st.button("⚡ RUN 360° LIVE AUDIT")

if run_clicked:
    with st.spinner("Scanning Functional Telemetry, Tab Navigation & ARIA Semantics..."):
        report = asyncio.run(run_omniguard_audit(target_url))

    score = report["health_score"]
    status = report["status"]
    violations = report["total_violations"]

    # Top Summary Banner
    c1, c2, c3 = st.columns(3)
    box_class = "score-box-pass" if status == "PASS" else "score-box-fail"
    score_color = "#00FF66" if status == "PASS" else "#FF3333"

    with c1:
        st.markdown(
            f'<div class="{box_class}"><div style="font-size:1.05rem;font-weight:800;letter-spacing:0.5px;">360° HEALTH SCORE</div>'
            f'<div style="font-size:2.1rem;font-weight:900;color:{score_color};">{score}/100</div></div>',
            unsafe_allow_html=True,
        )
    with c2:
        st.markdown(
            f'<div class="{box_class}"><div style="font-size:1.05rem;font-weight:800;letter-spacing:0.5px;">AUDIT VERDICT</div>'
            f'<div style="font-size:2.1rem;font-weight:900;color:{score_color};">{status}</div></div>',
            unsafe_allow_html=True,
        )
    with c3:
        st.markdown(
            f'<div class="{box_class}"><div style="font-size:1.05rem;font-weight:800;letter-spacing:0.5px;">TOTAL VIOLATIONS</div>'
            f'<div style="font-size:2.1rem;font-weight:900;color:{score_color};">{violations}</div></div>',
            unsafe_allow_html=True,
        )

    st.markdown("---")

    # 3 Pillars Breakdown
    p1 = report["pillars"]["1_functional_health"]
    p2 = report["pillars"]["2_keyboard_navigation"]
    p3 = report["pillars"]["3_screen_reader_semantics"]

    col1, col2, col3 = st.columns(3)

    with col1:
        badge1 = "✅ PASS" if p1["passed"] else "❌ FAIL"
        st.markdown(f'<div class="pillar-header">1. Functional Health ({badge1})</div>', unsafe_allow_html=True)
        if p1["passed"]:
            st.markdown('<div class="issue-card-pass">Zero console errors & zero failed HTTP requests.</div>', unsafe_allow_html=True)
        else:
            for err in p1["console_errors"]:
                st.markdown(f'<div class="issue-card-err">Console: {html.escape(err)}</div>', unsafe_allow_html=True)
            for net in p1["network_failures"]:
                st.markdown(f'<div class="issue-card-err">Network: {html.escape(net)}</div>', unsafe_allow_html=True)

    with col2:
        badge2 = "✅ PASS" if p2["passed"] else "❌ FAIL"
        st.markdown(f'<div class="pillar-header">2. Keyboard Audit ({badge2})</div>', unsafe_allow_html=True)
        if p2["passed"]:
            st.markdown('<div class="issue-card-pass">All interactive elements reachable with visible focus rings.</div>', unsafe_allow_html=True)
        else:
            for v in p2["violations"]:
                st.markdown(f'<div class="issue-card-warn">{html.escape(v)}</div>', unsafe_allow_html=True)

    with col3:
        badge3 = "✅ PASS" if p3["passed"] else "❌ FAIL"
        st.markdown(f'<div class="pillar-header">3. Screen-Reader ({badge3})</div>', unsafe_allow_html=True)
        if p3["passed"]:
            st.markdown('<div class="issue-card-pass">Valid lang attribute, alt tags, labels & semantic roles.</div>', unsafe_allow_html=True)
        else:
            for v in p3["violations"]:
                st.markdown(f'<div class="issue-card-warn">{html.escape(v)}</div>', unsafe_allow_html=True)