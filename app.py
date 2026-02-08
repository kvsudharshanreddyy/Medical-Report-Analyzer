
import streamlit as st
import pandas as pd
import sys
import os
import time
import random

# Make the src modules importable
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), 'src')))

try:
    from src import nlp_utils
    from src import pdf_parser
    from src import models
except ImportError as e:
    st.error(f"Error importing modules: {e}")
    st.stop()

# --- Config & Page Setup ---
st.set_page_config(
    page_title="Medical Report Analyzer",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better aesthetics
st.markdown("""



<style>
    /* Dark Theme Background */
    .stApp {
        background-color: #0e1117;
        color: #e0e0e0;
    }
    
    /* 3D Title Text - Neon Blue Glow */
    .main-header {
        font-size: 3rem;
        font-weight: 800;
        color: #448aff;
        text-shadow: 0 0 10px rgba(68, 138, 255, 0.3);
        padding-bottom: 20px;
    }

    /* 3D Card - Dark Surface with Depth */
    .card-3d {
        background-color: #1e2126; /* Dark grey card */
        border-radius: 15px;
        box-shadow: 0 8px 16px rgba(0,0,0,0.4), 0 2px 4px rgba(0,0,0,0.2); /* Deep dark shadows */
        padding: 25px;
        margin-bottom: 25px;
        transition: all 0.3s ease;
        border: 1px solid rgba(255,255,255,0.05); /* Subtle rim light */
    }
    .card-3d:hover {
        transform: translateY(-5px);
        box-shadow: 0 12px 24px rgba(0,0,0,0.5), 0 4px 8px rgba(0,0,0,0.3);
        border-color: rgba(68, 138, 255, 0.2);
    }

    /* 3D Metric Box - Dark with Accent */
    .metric-container {
        background-color: #1e2126;
        border-radius: 12px;
        padding: 15px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.3);
        text-align: center;
        border-left: 5px solid #448aff; /* Bright blue accent */
        transition: transform 0.2s;
    }
    .metric-container:hover {
        transform: scale(1.02);
        box-shadow: 0 6px 12px rgba(0,0,0,0.5);
    }
    
    .metric-value {
        font-size: 1.8rem;
        font-weight: bold;
        color: #ffffff; /* Bright white text */
    }
    .metric-label {
        font-size: 0.9rem;
        text-transform: uppercase;
        letter-spacing: 1px;
        color: #b0bec5; /* Muted grey text */
    }

    /* 3D Entity Pills - Vibrant Pop against Dark */
    .entity-tag {
        display: inline-block;
        padding: 6px 14px;
        border-radius: 20px;
        font-weight: 600;
        box-shadow: 0 4px 6px rgba(0,0,0,0.3);
        margin: 4px;
        transition: transform 0.2s;
        color: white;
        text-shadow: 0 1px 2px rgba(0,0,0,0.5);
    }
    .entity-tag:hover {
        transform: translateY(-2px);
        filter: brightness(1.1);
    }
    
    /* Brighter Gradients for Dark Mode */
    .tag-disease { background: linear-gradient(135deg, #ef5350, #c62828); }
    .tag-vital { background: linear-gradient(135deg, #ffa726, #ef6c00); }
    .tag-chemical { background: linear-gradient(135deg, #ab47bc, #7b1fa2); }
    .tag-person { background: linear-gradient(135deg, #42a5f5, #1565c0); }
    .tag-default { background: linear-gradient(135deg, #78909c, #455a64); }
</style>



""", unsafe_allow_html=True)

# --- Config & Disclaimers ---
def show_disclaimer():
    with st.expander("⚠️ DISCLAIMER: ACADEMIC DEMONSTRATION ONLY", expanded=False):
        st.warning(
            """
            **NOT A DIAGNOSTIC TOOL**
            This application is an academic demonstration of NLP and classification techniques.
            - **DO NOT** use for actual medical decision-making.
            - The system only extracts information explicitly present in the text.
            - All data is treated as de-identified.
            """
        )

# --- Sidebar ---
st.sidebar.image("https://img.icons8.com/color/96/000000/medical-doctor.png", width=80)
st.sidebar.title("MedAnalyzer")
st.sidebar.caption("v1.2.0 | Academic Demo")

st.sidebar.divider()

# Section 1: Data Source
st.sidebar.subheader("1. 📂 Data Source")
if os.path.exists("data/mtsamples.csv"):
    st.sidebar.success("✅ Kaggle Dataset Active")
    dataset_status = "Full Dataset"
elif os.path.exists("data/demo_medical_data.csv"):
    st.sidebar.info("🧪 Using Synthetic Data")
    dataset_status = "Synthetic Demo Data"
else:
    st.sidebar.error("❌ No Data Found")
    dataset_status = "None"

st.sidebar.markdown(f"**Status:** `{dataset_status}`")

# Section 2: Input Report
st.sidebar.subheader("2. 📝 Input Report")
input_option = st.sidebar.radio("Input Method", ("Paste Text", "Upload PDF"), label_visibility="collapsed")

report_text = ""
if input_option == "Paste Text":
    report_text = st.sidebar.text_area("Paste Report Content", height=250, 
        placeholder="e.g., 65-year-old male with history of hypertension...")
elif input_option == "Upload PDF":
    uploaded_pdf = st.sidebar.file_uploader("Upload PDF Report", type=['pdf'])
    if uploaded_pdf:
        with st.spinner("Processing PDF..."):
            report_text = pdf_parser.extract_text_from_pdf(uploaded_pdf)
            st.sidebar.success("PDF Extracted!")

analyze_btn = st.sidebar.button("Run Analysis", type="primary", use_container_width=True)

# Load Model
@st.cache_resource
def load_classifier():
    return models.load_model()

model = load_classifier()

# --- Main Content ---

st.markdown('<div class="main-header">🩺 Medical Report Analyzer</div>', unsafe_allow_html=True)
st.markdown("Automated insights from unstructured clinical text.")
show_disclaimer()

if analyze_btn and report_text:
    with st.spinner("Analyzing clinical text..."):
        # Emulate processing time for effect
        time.sleep(0.5) 
        
        # 1. Classification
        pred_type = "Unknown"
        pred_probs = {}
        if model:
            pred_type, pred_probs = models.predict_type(model, report_text)

        # 2. NLP Analysis
        entities = nlp_utils.extract_entities(report_text)
        urgency = nlp_utils.assess_urgency(report_text)
        abnormality = nlp_utils.detect_abnormality(report_text)
        summary = nlp_utils.generate_patient_friendly_summary(report_text, entities)

    # --- Dashboard Layout ---
    tab1, tab2, tab3 = st.tabs(["📊 Dashboard", "📑 Detailed Report", "🔍 Raw Text"])

    with tab1:

        # Top Metrics
        m1, m2, m3 = st.columns(3)
        with m1:
            st.markdown(f"""
            <div class="metric-container">
                <div class="metric-label">Predicted Specialty</div>
                <div class="metric-value">{pred_type}</div>
            </div>
            """, unsafe_allow_html=True)
            
        with m2:
            color = "#d32f2f" if urgency == "High" else "#2e7d32" 
            st.markdown(f"""
            <div class="metric-container">
                <div class="metric-label">Urgency Level</div>
                <div class="metric-value" style="color: {color}">{urgency}</div>
            </div>
            """, unsafe_allow_html=True)
            
        with m3:
            color = "#d32f2f" if abnormality == "Abnormal" else "#2e7d32"
            st.markdown(f"""
            <div class="metric-container">
                <div class="metric-label">Condition Check</div>
                <div class="metric-value" style="color: {color}">{abnormality}</div>
            </div>
            """, unsafe_allow_html=True)

        st.divider()

        # Split content
        col_left, col_right = st.columns([2, 1])

        with col_left:
            # 3D Card for Entities
            st.markdown('<div class="card-3d">', unsafe_allow_html=True)
            st.subheader("Extracted Entities")
            if entities:
                # Custom HTML for tags
                html_tags = ""
                for label, items in entities.items():
                    # Skip PERSON entities as requested
                    if label == "PERSON":
                        continue
                        
                    for item in items:
                        # Color coding based on type (heuristic)
                        color_class = "tag-default"
                        if label == "DISEASE" or label == "SYMPTOM": color_class = "tag-disease"
                        elif label == "CHEMICAL" or label == "DRUG": color_class = "tag-chemical"
                        elif label == "VITAL_SIGN": color_class = "tag-vital"
                        
                        html_tags += f'<span class="entity-tag {color_class}">{item} ({label})</span>'
                
                if html_tags:
                    st.markdown(html_tags, unsafe_allow_html=True)
                else:
                    st.info("No relevant clinical entities detected.")
            else:
                st.info("No specific entities detected by the NER model.")
            st.markdown('</div>', unsafe_allow_html=True)
            
            st.write("###")
            
            # 3D Card for Summary
            st.markdown('<div class="card-3d">', unsafe_allow_html=True)
            st.subheader("Patient Summary")
            st.info(summary)
            st.markdown('</div>', unsafe_allow_html=True)

        with col_right:
            st.subheader("Classification Confidence")
            if pred_probs:
                # Get top 5 using standard python sort
                sorted_probs = sorted(pred_probs.items(), key=lambda x: x[1], reverse=True)[:5]
                top_5_df = pd.DataFrame(sorted_probs, columns=["Specialty", "Confidence"])
                top_5_df.set_index("Specialty", inplace=True)
                
                st.bar_chart(top_5_df, color="#1E88E5")
            else:
                st.write("Model not available.")

    with tab2:
        st.header("Detailed Analysis")
        st.markdown(f"**Report Length:** {len(report_text)} characters")
        st.markdown(f"**Word Count:** {len(report_text.split())} words")
        
        st.markdown("### Entity Table")
        # Flatten entities for table view
        flat_entities = []
        for label, items in entities.items():
            for item in items:
                flat_entities.append({"Entity": item, "Type": label})
        
        if flat_entities:
            st.table(pd.DataFrame(flat_entities))
        else:
            st.write("No entities found.")

    with tab3:
        st.header("Raw Input")
        st.text_area("Analyzed Text", value=report_text, height=400, disabled=True)

elif analyze_btn and not report_text:
    st.error("⚠️ Please enter text or upload a PDF to analyze.")

else:
    # Landing State
    st.info("👈 Use the sidebar to upload a report or paste text to begin analysis.")
    
    st.markdown("### Try an Example")

    
    examples = [
        {
            "label": "High Urgency / Cardiology",
            "text": """Patient: John Doe (Male, 54)
Complaint: Severe crushing chest pain radiating to left arm, started 30 mins ago.
Vitals: HR 110 bpm, BP 160/100, Temp 98.6 F.
Objective: Diaphoretic, pale. EKG shows ST elevation in leads V1-V4.
Assessment: Acute Myocardial Infarction.
Plan: Activate STEMI protocol. Administer Aspirin, Nitroglycerin, Heparin. Immediate cardiology consult."""
        },
        {
            "label": "Medium Urgency / Orthopedic",
            "text": """Patient: Mike Ross (Male, 30)
History: Patient twisted right ankle while playing soccer. Unable to bear weight.
Exam: Swelling and bruising over lateral malleolus. No skin tenting. Pulses intact.
Vitals: Temp 98.4 F, HR 78.
Imaging: X-ray confirms non-displaced fracture of distal fibula.
Plan: CAM boot applied. RICE protocol. Orthopedic follow-up in 1 week."""
        },
        {
            "label": "Low Urgency / Dermatology",
            "text": """Patient: Sarah Lee (Female, 12)
Reason: Follow-up for eczema on antecubital fossa.
History: Rash has improved with moisturizing cream. No itching reported.
Exam: Mild lichenification, no active erythema or weeping.
Assessment: Atopic Dermatitis, controlled.
Plan: Continue emollients. Return PRN (as needed)."""
        }
    ]
    
    if st.button("Load Random Example 🎲"):
        selected_example = random.choice(examples)
        st.subheader(f"Example: {selected_example['label']}")
        st.code(selected_example['text'], language='text')
        st.success("✨ Example generated! Copy this text into the sidebar to analyze.")

