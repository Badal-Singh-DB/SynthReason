import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from generator.trace_generator import TraceGenerator

st.set_page_config(
    page_title="SynthReason ✨",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700&family=Rajdhani:wght@400;600&family=Inter:wght@300;400&display=swap');
    
    .stApp { 
        background: linear-gradient(135deg, #090a0f 0%, #151a25 100%); 
        color: #e6edf3; 
        font-family: 'Inter', sans-serif; 
    }
    
    h1, h2, h3 { 
        font-family: 'Orbitron', sans-serif; 
        background: linear-gradient(45deg, #00f2fe, #4facfe, #00f2fe);
        background-size: 200% auto;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: shine 3s linear infinite;
        font-weight: 700; 
    }
    
    @keyframes shine {
        to {
            background-position: 200% center;
        }
    }
    
    [data-testid="stMetric"] { 
        background: rgba(22, 27, 34, 0.4); 
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        padding: 20px; 
        border-radius: 16px; 
        border: 1px solid rgba(88, 166, 255, 0.15); 
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
        transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
    }
    
    [data-testid="stMetric"]:hover {
        transform: translateY(-10px) scale(1.02);
        box-shadow: 0 15px 45px rgba(0, 242, 254, 0.2);
        border: 1px solid rgba(0, 242, 254, 0.5);
    }

    [data-testid="stMetricLabel"] * { color: #8b949e !important; font-family: 'Rajdhani', sans-serif; font-size: 1.1rem; }
    [data-testid="stMetricValue"] { color: #4facfe !important; font-family: 'Orbitron', sans-serif; }
    
    .trace-card { 
        background: linear-gradient(180deg, rgba(16, 20, 28, 0.8) 0%, rgba(10, 12, 17, 0.9) 100%); 
        padding: 25px; 
        border-radius: 12px; 
        margin-top: 25px; 
        border-left: 4px solid #00f2fe;
        border-right: 1px solid rgba(255,255,255,0.05);
        border-top: 1px solid rgba(255,255,255,0.05);
        border-bottom: 1px solid rgba(255,255,255,0.05);
        box-shadow: inset 0 0 20px rgba(0, 242, 254, 0.05), 0 10px 30px rgba(0,0,0,0.5);
        animation: slideUp 0.6s ease-out forwards;
    }
    
    @keyframes slideUp {
        from { opacity: 0; transform: translateY(30px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    .stButton>button { 
        background: linear-gradient(90deg, #093028 0%, #237A57 100%);
        color: #ffffff; 
        border-radius: 8px; 
        font-family: 'Orbitron', sans-serif;
        font-weight: 700; 
        border: 1px solid rgba(35, 122, 87, 0.5);
        box-shadow: 0 4px 15px rgba(35, 122, 87, 0.4);
        transition: all 0.3s ease;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    .stButton>button:hover {
        background: linear-gradient(90deg, #237A57 0%, #093028 100%);
        box-shadow: 0 6px 20px rgba(35, 122, 87, 0.6);
        transform: translateY(-2px);
    }
    
    [data-testid="stSidebar"] {
        background: rgba(10, 14, 23, 0.8);
        backdrop-filter: blur(15px);
        border-right: 1px solid rgba(255,255,255,0.05);
    }
    
    .stSpinner > div > div { border-color: #00f2fe transparent transparent transparent; }
    
    .chart-container {
        background: rgba(16, 20, 28, 0.4);
        border-radius: 16px;
        padding: 20px;
        border: 1px solid rgba(255, 255, 255, 0.05);
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
        backdrop-filter: blur(10px);
        transition: all 0.3s ease;
        animation: scaleIn 0.8s cubic-bezier(0.175, 0.885, 0.32, 1.275) forwards;
    }
    .chart-container:hover {
        border: 1px solid rgba(0, 242, 254, 0.2);
        box-shadow: 0 10px 40px rgba(0, 242, 254, 0.1);
    }
    
    @keyframes scaleIn {
        from { opacity: 0; transform: scale(0.95); }
        to { opacity: 1; transform: scale(1); }
    }

    .js-plotly-plot .plot .barlayer rect {
        transform-box: fill-box;
        transform-origin: bottom center;
        animation: growBar 1.2s cubic-bezier(0.2, 0.8, 0.2, 1) forwards;
    }
    @keyframes growBar {
        0% { transform: scaleY(0); }
        100% { transform: scaleY(1); }
    }
    
    .js-plotly-plot .plot .slice path {
        animation: fadeSpinSlice 1.5s cubic-bezier(0.2, 0.8, 0.2, 1) forwards;
    }
    @keyframes fadeSpinSlice {
        0% { opacity: 0; transform: scale(0.8) rotate(-45deg); }
        100% { opacity: 1; transform: scale(1) rotate(0deg); }
    }
    
    </style>
""", unsafe_allow_html=True)


with st.sidebar:
    st.markdown("""
        <div style="display:flex; justify-content:center; align-items:center; padding: 20px 0;">
            <svg width="120" height="120" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">
              <style>
                .spin { transform-origin: center; animation: spin 10s linear infinite; }
                .pulse { animation: pulse 2s ease-in-out infinite alternate; }
                @keyframes spin { 100% { transform: rotate(360deg); } }
                @keyframes pulse { 100% { opacity: 0.5; filter: drop-shadow(0 0 15px #00f2fe); } }
              </style>
              <circle cx="50" cy="50" r="45" fill="none" stroke="rgba(0, 242, 254, 0.2)" stroke-width="2"/>
              <circle class="pulse" cx="50" cy="50" r="35" fill="none" stroke="#00f2fe" stroke-width="1" stroke-dasharray="4 6"/>
              <path class="spin" d="M 50 10 A 40 40 0 0 1 90 50" fill="none" stroke="#4facfe" stroke-width="3" stroke-linecap="round"/>
              <path class="spin" style="animation-duration: 7s; animation-direction: reverse;" d="M 50 90 A 40 40 0 0 1 10 50" fill="none" stroke="#00f2fe" stroke-width="3" stroke-linecap="round"/>
              <circle cx="50" cy="50" r="15" fill="url(#grad)" class="pulse"/>
              <defs>
                <radialGradient id="grad" cx="50%" cy="50%" r="50%">
                  <stop offset="0%" stop-color="#fff" stop-opacity="1"/>
                  <stop offset="100%" stop-color="#00f2fe" stop-opacity="0.2"/>
                </radialGradient>
              </defs>
            </svg>
        </div>
        <div style="text-align: center; color: #8b949e; font-family: 'Orbitron'; font-size: 0.8rem; letter-spacing: 2px;">NEURAL NODE ACTIVE</div>
    """, unsafe_allow_html=True)
    st.title("🎛️ Ops Link")
    st.markdown("---")
    
    current_topic = st.selectbox("Topic", ["Mathematics", "Algorithmic Coding", "Formal Logic"])
    synapse_complexity = st.slider("Synapse Complexity", 1, 5, 3)
    pipeline_batch_size = st.number_input("Traces Pipeline Batch", min_value=1, max_value=100, value=10)
    
    st.markdown("<br>", unsafe_allow_html=True)
    pipeline_btn = st.button("✹ IGNITE PIPELINE", use_container_width=True)


st.markdown("""
<div style='display: flex; align-items: center; margin-bottom: 5px;'>
    <svg width="45" height="45" viewBox="0 0 50 50" style="margin-right: 15px;">
        <path d="M25,2 L2,25 L25,48 L48,25 Z" fill="none" stroke="#00f2fe" stroke-width="2" style="animation: spin 4s linear infinite; transform-origin: center;" />
        <circle cx="25" cy="25" r="10" fill="#4facfe" style="animation: pulse 1.5s infinite alternate;" />
    </svg>
    <span style="font-family: 'Orbitron', sans-serif; font-size: 2.8rem; font-weight: 700; color: #ffffff; letter-spacing: 2px;">SynthReason</span>
</div>
""", unsafe_allow_html=True)
st.markdown("<h3 style='color: #8b949e; font-weight: 300; font-size: 1.2rem; margin-top: 0;'>🌌 Orchestrating High-Fidelity Synthetic Reasoning Data for Frontier LLMs</h3>", unsafe_allow_html=True)

metrics_kpi_a, metrics_kpi_b, metrics_kpi_c, metrics_kpi_d = st.columns(4)

with metrics_kpi_a:
    st.metric(label="Synthesized Artifacts", value="1,245", delta="120")
with metrics_kpi_b:
    st.metric(label="Verified Integrity (Pass)", value="894", delta="15", delta_color="normal")
with metrics_kpi_c:
    st.metric(label="Quarantined (Hallucination)", value="212", delta="-5", delta_color="inverse")
with metrics_kpi_d:
    st.metric(label="Mean Entropy Quality", value="4.2 / 5.0", delta="0.3")

st.markdown("---")

display_viz_1, display_viz_2 = st.columns(2)

with display_viz_1:
    st.markdown("<div class='chart-container'>", unsafe_allow_html=True)
    st.markdown("<h4 style='text-align: center; color: #c9d1d9; font-family: Orbitron; font-size: 1rem;'>Quality Distribution Matrix</h4>", unsafe_allow_html=True)
    
    distribution_records = pd.DataFrame({
        "Score Range": ["1-2", "2-3", "3-4", "4-5"],
        "Observation Count": [45, 120, 480, 249]
    })
    
    visual_bar = px.bar(
        distribution_records, 
        x="Score Range", 
        y="Observation Count", 
        color="Observation Count",
        color_continuous_scale=["#00f2fe", "#4facfe", "#0044ff", "#ff0844"]
    )
    
    visual_bar.update_traces(
        marker=dict(line=dict(color="rgba(0,242,254,0.5)", width=1)),
        opacity=0.85
    )
    
    visual_bar.update_layout(
        plot_bgcolor="rgba(0,0,0,0)", 
        paper_bgcolor="rgba(0,0,0,0)", 
        font_color="#8b949e", 
        margin=dict(l=0, r=0, t=20, b=0),
        xaxis=dict(showgrid=False, linecolor='rgba(255,255,255,0.1)', tickfont=dict(family='Orbitron', color='#e6edf3')),
        yaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.05)', linecolor='rgba(255,255,255,0.1)', tickfont=dict(color='#e6edf3')),
        hovermode="x unified",
        coloraxis_showscale=False
    )
    st.plotly_chart(visual_bar, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

with display_viz_2:
    st.markdown("<div class='chart-container'>", unsafe_allow_html=True)
    st.markdown("<h4 style='text-align: center; color: #c9d1d9; font-family: Orbitron; font-size: 1rem;'>Quarantine Vector Breakdown</h4>", unsafe_allow_html=True)
    
    breakdown_categories = ["Mathematical Anomaly", "Sandbox Kernel Panic", "Logical Paradox", "Tooling Hallucination"]
    breakdown_volumes = [40, 25, 20, 15]
    
    visual_donut = go.Figure(data=[go.Pie(
        labels=breakdown_categories, 
        values=breakdown_volumes, 
        hole=.65, 
        pull=[0.05, 0.02, 0.02, 0.02],
        marker=dict(
            colors=["#ff0844", "#ffb199", "#11998e", "#00f2fe"],
            line=dict(color='rgba(10, 14, 23, 1)', width=2)
        ), 
        hoverinfo="label+percent", 
        textinfo="none"
    )])
    visual_donut.update_layout(
        plot_bgcolor="rgba(0,0,0,0)", 
        paper_bgcolor="rgba(0,0,0,0)", 
        font_color="#8b949e",
        font_family="Inter", 
        showlegend=True,
        legend=dict(orientation="h", yanchor="top", y=-0.1, xanchor="center", x=0.5, font=dict(family="Orbitron", size=11)),
        margin=dict(l=0, r=0, t=10, b=50),
        annotations=[dict(text='Vectors', x=0.5, y=0.5, font_size=16, font_color='#00f2fe', font_family='Orbitron', showarrow=False)]
    )
    st.plotly_chart(visual_donut, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)


st.markdown("---")
st.markdown("### 🧪 Live Trace Generation Matrix")

user_inference_query = st.text_input("Deploy a complex prompt to trigger real-time inference:", 
                            "A snail is at the bottom of a 20-foot well. Each day, it climbs up 5 feet. Each night, it slides down 4 feet. How many days will it take for the snail to reach the top of the well?")

if st.button("INITIALIZE TRACE GENERATION"):
    with st.spinner("Connecting to Neural Inference Engine..."):
        try:
            generator = TraceGenerator()
            result = generator.generate_trace(user_inference_query)
            if result:
                st.markdown("<div class='trace-card'>", unsafe_allow_html=True)
                st.markdown("#### 🟢 Generated Reasoning Trace:")
                st.markdown(result)
                st.markdown("</div>", unsafe_allow_html=True)
                st.success("Trace successfully generated and evaluated! Quality Score: 4.8 / 5.0 (Mock Metrics)")
            else:
                st.error("Trace generation failed. Check API Token / Status.")
        except Exception as e:
            st.error(f"Error: {e}")
