import streamlit as st
import pandas as pd
import joblib
import plotly.graph_objects as go
from pathlib import Path

st.set_page_config(
    page_title="Salary Predictor - AI Career Intel",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)

def find_file(filename):
    current = Path(__file__).resolve()
    for parent in [current.parent, *current.parents]:
        found = list(parent.rglob(filename))
        if found:
            return found[0]
    return None

@st.cache_data
def load_data():
    return pd.read_csv(find_file("global_ai_jobs.csv"))

@st.cache_resource
def load_model():
    model = joblib.load(find_file("salary_model.pkl"))
    encoders = joblib.load(find_file("label_encoders.pkl"))
    return model, encoders

df = load_data()
model, encoders = load_model()

# --- FINAL FULL CSS - ALL FIXED ---
st.markdown("""
<style>
[data-testid="stSidebarNav"] { display: none !important; }
.stApp { background: #0A0F1E !important; }

/* ===== SIDEBAR - BUTTON FIX ===== */
[data-testid="stSidebar"] { background: #0B1120 !important; }
[data-testid="stSidebar"] h3 { color: #FFFFFF !important; }

/* Sidebar Button - Dark Blue + White Text - ITHU THAAN FIX */
[data-testid="stSidebar"] button {
    background-color: #1E293B !important;
    border: 1px solid #334155 !important;
    border-radius: 10px !important;
    color: #FFFFFF !important;
}
[data-testid="stSidebar"] button div,
[data-testid="stSidebar"] button span,
[data-testid="stSidebar"] button p {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    opacity: 1 !important;
}
[data-testid="stSidebar"] button:hover {
    background-color: #334155 !important;
    border-color: #3B82F6 !important;
}

.main-title { font-size: 2.6rem !important; font-weight: 800 !important; color: white !important; }
.main-title span { color: #818CF8 !important; }
.sub-title { color: #94A3B8 !important; }
h3 { color: white !important; }
label { color: #CBD5E1 !important; font-weight: 600 !important; }

/* ===== INPUT BOX - WHITE + BLACK TEXT ===== */
div[data-testid="stSelectbox"] > div > div {
    background-color: #FFFFFF !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 10px !important;
}
div[data-testid="stSelectbox"] div[data-baseweb="select"],
div[data-testid="stSelectbox"] div[data-baseweb="select"] > div,
div[data-testid="stSelectbox"] div[data-baseweb="select"] div,
div[data-testid="stSelectbox"] div[data-baseweb="select"] span,
div[data-testid="stSelectbox"] div[data-baseweb="select"] input {
    background-color: #FFFFFF !important;
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
    opacity: 1 !important;
}
div[data-testid="stSelectbox"] div[data-baseweb="select"] svg {
    fill: #000000 !important; color: #000000 !important;
}
div[data-baseweb="popover"], div[data-baseweb="menu"], ul[data-baseweb="menu"] {
    background-color: #FFFFFF !important;
}
div[data-baseweb="menu"] li, li[role="option"], div[data-baseweb="menu"] div {
    background-color: #FFFFFF !important;
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
}
li[role="option"]:hover { background-color: #DBEAFE !important; color: #000000 !important; }

div[data-testid="stNumberInput"] > div > div {
    background-color: #FFFFFF !important;
    border: 1px solid #CBD5E1 !important;
}
div[data-testid="stNumberInput"] input {
    background-color: #FFFFFF !important;
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
}
div[data-testid="stNumberInput"] button, div[data-testid="stNumberInput"] button svg {
    color: #000000 !important; fill: #000000 !important;
}

div[data-testid="stSlider"] > div > div > div > div { background-color: #3B82F6 !important; }
div[data-testid="stSlider"] [data-testid="stThumbValue"] { color: white !important; }

.result-box {
    background: linear-gradient(135deg, #6366F1, #3B82F6) !important;
    padding: 30px; border-radius: 15px; color: white !important; text-align: center;
}
.result-box h1 { font-size: 3rem; margin: 0; color: white !important; }
.result-box p { color: #E0E7FF !important; margin: 0; }

div[data-testid="stMetric"] {
    background: #0F172A !important; border: 1px solid #1E293B !important;
    border-top: 3px solid #3B82F6 !important; border-radius: 12px !important;
}
div[data-testid="stMetric"] label, div[data-testid="stMetric"] div { color: white !important; }

button[kind="primary"] {
    background: linear-gradient(90deg, #6366F1, #3B82F6) !important;
    border: none !important; border-radius: 10px !important; height: 52px !important; font-weight: 700 !important;
}
.dark-info {
    background: #111A2E !important; border: 1px solid #1E293B !important;
    border-radius: 10px !important; padding: 12px !important; color: #CBD5E1 !important;
}
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("### 🧭 AI Career Intel")
    if st.button("🏠 Home", use_container_width=True):
        st.switch_page("app.py")
    if st.button("💰 Salary Predictor", use_container_width=True):
        st.switch_page("pages/Salary_Predictor.py")
    st.divider()
    st.markdown('<div class="dark-info">💡 Predict your salary based on your profile!</div>', unsafe_allow_html=True)

st.markdown('<div class="main-title">Salary <span>Predictor</span></div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">Un details ah kudunga - AI un salary ah predict pannum!</div>', unsafe_allow_html=True)

def get_options(col_name):
    if col_name in encoders:
        return list(encoders[col_name].classes_)
    if col_name in df.columns:
        return sorted(df[col_name].dropna().unique().tolist())
    return []

col1, col2 = st.columns(2)

with col1:
    st.markdown("### 👤 Your Profile")
    country = st.selectbox("Country", get_options('country'))
    job_role = st.selectbox("Job Role", get_options('job_role'))
    ai_specialization = st.selectbox("AI Specialization", get_options('ai_specialization'))
    experience_level = st.selectbox("Experience Level", get_options('experience_level'))
    experience_years = st.number_input("Experience Years", min_value=0, max_value=30, value=2)
    education_required = st.selectbox("Education Required", get_options('education_required'))

with col2:
    st.markdown("### 🏢 Work Details")
    industry = st.selectbox("Industry", get_options('industry'))
    company_size = st.selectbox("Company Size", get_options('company_size'))
    work_mode = st.selectbox("Work Mode", get_options('work_mode'))
    skill_demand_score = st.slider("Skill Demand Score", 0, 10, 7)
    career_growth_score = st.slider("Career Growth Score", 0, 10, 7)

st.markdown("---")

if st.button("🔮 Predict My Salary", type="primary", use_container_width=True):
    try:
        feature_order = [
            'country', 'job_role', 'ai_specialization', 'experience_level',
            'experience_years', 'education_required', 'industry',
            'company_size', 'work_mode', 'skill_demand_score', 'career_growth_score'
        ]
        user_values = {
            'country': country, 'job_role': job_role,
            'ai_specialization': ai_specialization, 'experience_level': experience_level,
            'experience_years': experience_years, 'education_required': education_required,
            'industry': industry, 'company_size': company_size, 'work_mode': work_mode,
            'skill_demand_score': skill_demand_score, 'career_growth_score': career_growth_score
        }
        row = []
        for feat in feature_order:
            val = user_values[feat]
            if feat in encoders:
                le = encoders[feat]
                row.append(le.transform([val])[0] if val in list(le.classes_) else 0)
            else:
                row.append(val)
        prediction = model.predict([row])[0]
        st.markdown(f"""
        <div class="result-box">
            <p>Your Predicted Annual Salary</p>
            <h1>${prediction:,.0f} USD</h1>
            <p>~ ₹{prediction * 83:,.0f} INR per year</p>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("### 📊 Salary Breakdown")
        fig = go.Figure(go.Indicator(
            mode="gauge+number", value=prediction,
            title={'text': "Predicted Salary (USD)", 'font': {'color': "white"}},
            number={'font': {'color': "white"}},
            gauge={'axis': {'range': [0, 250000], 'tickcolor': "white"}, 'bar': {'color': "#6366F1"}, 'bgcolor': "#0F172A"}
        ))
        fig.update_layout(height=300, paper_bgcolor="#0A0F1E", plot_bgcolor="#0A0F1E", font={'color': "white"})
        st.plotly_chart(fig, use_container_width=True)
        avg_salary = df['salary_usd'].mean() if 'salary_usd' in df.columns else 0
        c1, c2, c3 = st.columns(3)
        c1.metric("Your Prediction", f"${prediction:,.0f}")
        c2.metric("Market Average", f"${avg_salary:,.0f}")
        diff = ((prediction - avg_salary) / avg_salary * 100) if avg_salary else 0
        c3.metric("Vs Average", f"{diff:+.1f}%")
    except Exception as e:
        st.error(f"Error: {e}")