import streamlit as st
import pandas as pd
import pickle
from pathlib import Path

st.set_page_config(
    page_title="Telecom Customer Churn Analytics Platform",
    page_icon="📊",
    layout="wide",
)

# Custom CSS for modern SaaS styling
page_style = """
<style>
* {
    font-family: "Segoe UI", Tahoma, Geneva, Verdana, sans-serif;
}

body {
    background: linear-gradient(135deg, #f1f5f9 0%, #eef2ff 100%);
}

.stApp {
    background: linear-gradient(135deg, #f1f5f9 0%, #eef2ff 100%);
}

/* Header Section */
.header-container {
    text-align: center;
    margin-bottom: 2.5rem;
    padding: 2rem;
    background: white;
    border-radius: 24px;
    box-shadow: 0 10px 30px rgba(15, 23, 42, 0.06);
    border: 1px solid rgba(226, 232, 240, 0.4);
}

.header-title {
    background: linear-gradient(135deg, #7c3aed 0%, #2563eb 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    font-size: 2.8rem;
    font-weight: 800;
    margin: 0;
    line-height: 1.2;
}

.header-subtitle {
    color: #64748b;
    font-size: 1rem;
    margin-top: 0.75rem;
    font-weight: 500;
}

/* Cards */
.card, .input-card, .result-card, .insight-card, .summary-card {
    background: white;
    border-radius: 22px;
    box-shadow: 0 15px 35px rgba(15, 23, 42, 0.08);
    padding: 2rem;
    border: 1px solid rgba(226, 232, 240, 0.5);
}

.card-title {
    font-size: 1.25rem;
    font-weight: 700;
    margin-bottom: 1.5rem;
    color: #0f172a;
    display: flex;
    align-items: center;
    gap: 0.75rem;
}

/* Inputs */
.stSlider, .stNumberInput, .stSelectbox {
    margin-bottom: 1.25rem;
}

.stSlider > label, .stNumberInput > label, .stSelectbox > label {
    font-weight: 600;
    color: #0f172a;
}

/* Button */
.prediction-button .stButton > button {
    width: 100%;
    background: linear-gradient(135deg, #7c3aed 0%, #2563eb 100%);
    color: white;
    border: none;
    border-radius: 12px;
    padding: 1rem;
    font-size: 1.05rem;
    font-weight: 700;
    cursor: pointer;
    box-shadow: 0 12px 28px rgba(124, 58, 237, 0.25);
    transition: all 0.3s ease;
    margin-top: 1rem;
}

.prediction-button .stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 16px 36px rgba(124, 58, 237, 0.35);
}

/* Probability Display */
.probability-display {
    text-align: center;
    margin: 2rem 0;
}

.probability-value {
    font-size: 3.5rem;
    font-weight: 800;
    color: #0f172a;
    margin: 1rem 0;
}

.probability-label {
    font-size: 0.95rem;
    color: #64748b;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.05em;
}

/* Risk Badge */
.risk-badge {
    display: inline-flex;
    align-items: center;
    gap: 0.5rem;
    padding: 0.75rem 1.5rem;
    border-radius: 999px;
    font-weight: 700;
    font-size: 1rem;
    margin: 1rem 0;
}

.risk-high {
    background: rgba(239, 68, 68, 0.15);
    color: #dc2626;
}

.risk-medium {
    background: rgba(249, 115, 22, 0.15);
    color: #d97706;
}

.risk-low {
    background: rgba(34, 197, 94, 0.15);
    color: #16a34a;
}

/* Summary Cards */
.summary-container {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
    gap: 1.5rem;
    margin-top: 2rem;
}

.summary-card {
    padding: 1.5rem;
    text-align: center;
}

.summary-value {
    font-size: 2.2rem;
    font-weight: 800;
    color: #0f172a;
    margin: 0.5rem 0;
}

.summary-label {
    font-size: 0.9rem;
    color: #64748b;
    font-weight: 600;
}

/* Insight Cards */
.insights-container {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
    gap: 1.5rem;
    margin-top: 1.5rem;
}

.insight-card {
    padding: 1.75rem;
    border-left: 4px solid;
}

.insight-green {
    background: linear-gradient(135deg, rgba(34, 197, 94, 0.08) 0%, rgba(34, 197, 94, 0.02) 100%);
    border-left-color: #22c55e;
}

.insight-yellow {
    background: linear-gradient(135deg, rgba(249, 115, 22, 0.08) 0%, rgba(249, 115, 22, 0.02) 100%);
    border-left-color: #f97316;
}

.insight-blue {
    background: linear-gradient(135deg, rgba(59, 130, 246, 0.08) 0%, rgba(59, 130, 246, 0.02) 100%);
    border-left-color: #3b82f6;
}

.insight-title {
    font-weight: 700;
    color: #0f172a;
    margin-bottom: 0.5rem;
    font-size: 1.05rem;
}

.insight-text {
    color: #475569;
    font-size: 0.95rem;
    line-height: 1.6;
}

/* Input Summary Table */
.stTable {
    border-radius: 12px;
    overflow: hidden;
}

/* Table styling */
table {
    width: 100%;
    border-collapse: collapse;
}

th {
    background: linear-gradient(135deg, rgba(124, 58, 237, 0.08) 0%, rgba(37, 99, 235, 0.08) 100%);
    color: #0f172a;
    font-weight: 700;
    padding: 1rem;
    text-align: left;
    border-bottom: 2px solid rgba(226, 232, 240, 0.5);
}

td {
    padding: 0.85rem 1rem;
    border-bottom: 1px solid rgba(226, 232, 240, 0.3);
    color: #475569;
}

</style>
"""

st.markdown(page_style, unsafe_allow_html=True)

# Model loading configuration
ROOT_DIR = Path(__file__).resolve().parent.parent
MODEL_FILES = {
    "Random Forest": ROOT_DIR / "models" / "random_forest.pkl",
    "Logistic Regression": ROOT_DIR / "models" / "logistic_regression.pkl",
}

MODEL_METADATA = {
    "Random Forest": {
        "name": "Random Forest",
        "accuracy": 0.7537,
        "description": "Ensemble decision-tree model with strong performance.",
    },
    "Logistic Regression": {
        "name": "Logistic Regression",
        "accuracy": 0.7757,
        "description": "Interpretable linear model with probability output.",
    },
}


def load_default_model():
    """Load the first available trained model."""
    for preferred in ["Random Forest", "Logistic Regression"]:
        path = MODEL_FILES.get(preferred)
        if path and path.exists():
            with open(path, "rb") as model_file:
                return preferred, pickle.load(model_file)
    raise FileNotFoundError("No trained model file found in the models directory.")


def get_risk_info(probability):
    """Return risk label, color, and emoji based on probability."""
    if probability >= 0.7:
        return "High Risk", "#ef4444", "🔴"
    if probability >= 0.4:
        return "Medium Risk", "#f97316", "🟠"
    return "Low Risk", "#22c55e", "🟢"


def render_donut_svg(probability):
    """Render inline SVG donut chart."""
    percent = probability * 100
    if probability >= 0.7:
        stroke_color = "#ef4444"
    elif probability >= 0.4:
        stroke_color = "#f97316"
    else:
        stroke_color = "#22c55e"

    return f"""
    <div style="display:flex; justify-content:center; align-items:center; margin:2rem 0;">
        <svg width="260" height="260" viewBox="0 0 42 42">
            <circle cx="21" cy="21" r="15.9155" fill="transparent" stroke="#e2e8f0" stroke-width="5.5" />
            <circle cx="21" cy="21" r="15.9155" fill="transparent" stroke="{stroke_color}" stroke-width="5.5"
                stroke-dasharray="{percent:.1f} 100" stroke-dashoffset="0" stroke-linecap="round" 
                style="filter: drop-shadow(0 4px 8px rgba(0,0,0,0.1));" />
            <text x="21" y="20" text-anchor="middle" dominant-baseline="middle" font-size="9" fill="#0f172a" font-weight="800">{percent:.0f}%</text>
            <text x="21" y="28" text-anchor="middle" dominant-baseline="middle" font-size="2.5" fill="#64748b" font-weight="600">Churn</text>
        </svg>
    </div>
    """


# Load model
try:
    model_name, model = load_default_model()
    metadata = MODEL_METADATA.get(model_name, {})
except FileNotFoundError as e:
    st.error(f"❌ {str(e)}")
    st.stop()

# ========== HEADER SECTION ==========
st.markdown(
    '''
    <div class="header-container">
        <div class="header-title">📊 Telecom Customer Churn Analytics Platform</div>
        <div class="header-subtitle">Predict customer churn with AI-powered insights and business recommendations</div>
    </div>
    ''',
    unsafe_allow_html=True,
)

# ========== MAIN LAYOUT ==========
col1, col2 = st.columns([1, 1], gap="large")

# ========== LEFT COLUMN: INPUT CARD ==========
with col1:
    st.markdown('<div class="card input-card">', unsafe_allow_html=True)
    st.markdown('<div class="card-title">🧾 Customer Information</div>', unsafe_allow_html=True)

    tenure = st.slider("📅 Tenure (months)", min_value=0, max_value=72, value=12)
    monthly_charges = st.number_input("💳 Monthly Charges ($)", min_value=0.0, value=70.0, step=0.5, format="%.2f")
    contract = st.selectbox("📋 Contract Type", ["Month-to-month", "One year", "Two year"])
    internet_service = st.selectbox("🌐 Internet Service", ["DSL", "Fiber optic", "No"])
    payment_method = st.selectbox("💰 Payment Method", ["Electronic check", "Mailed check", "Bank transfer", "Credit card"])

    st.markdown('<div class="prediction-button">', unsafe_allow_html=True)
    predict_button = st.button("🚀 Predict Churn Risk", use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

    # Input Summary Table
    st.markdown('<div style="margin-top: 2rem;"></div>', unsafe_allow_html=True)
    st.markdown('<div style="font-size: 0.9rem; font-weight: 700; color: #64748b; text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 1rem;">Input Summary</div>', unsafe_allow_html=True)
    summary_df = pd.DataFrame(
        [
            {
                "Tenure": f"{tenure} months",
                "Monthly Charges": f"${monthly_charges:.2f}",
                "Contract": contract,
                "Internet": internet_service,
                "Payment": payment_method[:8] + "...",
            }
        ]
    )
    st.table(summary_df)

    st.markdown('</div>', unsafe_allow_html=True)

# ========== RIGHT COLUMN: RESULT CARD ==========
with col2:
    st.markdown('<div class="card result-card">', unsafe_allow_html=True)
    st.markdown('<div class="card-title">📊 Prediction Results</div>', unsafe_allow_html=True)

    if predict_button:
        # Prepare input data
        input_df = pd.DataFrame(
            [
                {
                    "tenure": tenure,
                    "MonthlyCharges": monthly_charges,
                    "Contract": contract,
                }
            ]
        )

        # Make prediction
        prediction = model.predict(input_df)[0]
        probability = model.predict_proba(input_df)[0][1]
        risk_label, risk_color, risk_emoji = get_risk_info(probability)

        # Display probability
        st.markdown(
            f'''
            <div class="probability-display">
                <div class="probability-label">Churn Probability</div>
                <div class="probability-value">{probability * 100:.1f}%</div>
            </div>
            ''',
            unsafe_allow_html=True,
        )

        # Display donut chart
        st.markdown(render_donut_svg(probability), unsafe_allow_html=True)

        # Display risk badge
        risk_class = "risk-high" if probability >= 0.7 else "risk-medium" if probability >= 0.4 else "risk-low"
        st.markdown(
            f'''
            <div style="text-align: center;">
                <div class="risk-badge {risk_class}">
                    {risk_emoji} {risk_label}
                </div>
            </div>
            ''',
            unsafe_allow_html=True,
        )

        # Model info
        st.markdown(
            f'''
            <div style="margin-top: 1.5rem; padding-top: 1.5rem; border-top: 1px solid rgba(226, 232, 240, 0.5);">
                <div style="font-size: 0.9rem; color: #64748b; margin-bottom: 0.5rem;"><strong>Model:</strong> {model_name}</div>
                <div style="font-size: 0.9rem; color: #64748b;"><strong>Model Accuracy:</strong> {metadata.get("accuracy", 0) * 100:.1f}%</div>
            </div>
            ''',
            unsafe_allow_html=True,
        )

    else:
        st.markdown(
            '''
            <div style="text-align: center; padding: 3rem 0; color: #94a3b8;">
                <div style="font-size: 1.1rem; font-weight: 500;">👈 Click "Predict Churn Risk" to generate prediction</div>
            </div>
            ''',
            unsafe_allow_html=True,
        )

    st.markdown('</div>', unsafe_allow_html=True)

# ========== SUMMARY CARDS (BELOW) ==========
if predict_button:
    st.markdown('<div style="height: 1.5rem;"></div>', unsafe_allow_html=True)

    col1_sum, col2_sum, col3_sum = st.columns(3, gap="large")

    with col1_sum:
        st.markdown(
            f'''
            <div class="summary-card">
                <div class="summary-label">💯 Churn Probability</div>
                <div class="summary-value">{probability * 100:.1f}%</div>
            </div>
            ''',
            unsafe_allow_html=True,
        )

    with col2_sum:
        st.markdown(
            f'''
            <div class="summary-card">
                <div class="summary-label">⚠️ Risk Level</div>
                <div class="summary-value" style="color: {risk_color};">{risk_label}</div>
            </div>
            ''',
            unsafe_allow_html=True,
        )

    with col3_sum:
        st.markdown(
            f'''
            <div class="summary-card">
                <div class="summary-label">🎯 Model Accuracy</div>
                <div class="summary-value">{metadata.get("accuracy", 0) * 100:.1f}%</div>
            </div>
            ''',
            unsafe_allow_html=True,
        )

# ========== BUSINESS INSIGHTS SECTION ==========
st.markdown('<div style="height: 2rem;"></div>', unsafe_allow_html=True)

st.markdown('<div class="card">', unsafe_allow_html=True)
st.markdown('<div class="card-title">💡 Business Insights & Recommendations</div>', unsafe_allow_html=True)

st.markdown(
    '''
    <div class="insights-container">
        <div class="insight-card insight-green">
            <div class="insight-title">✅ Action: Retention Strategy</div>
            <div class="insight-text">Prioritize retention offers for customers with low tenure and month-to-month contracts. These segments have the highest churn risk.</div>
        </div>
        <div class="insight-card insight-yellow">
            <div class="insight-title">⚠️ Warning: Immediate Outreach</div>
            <div class="insight-text">Customers with probability above 70% should receive immediate outreach and personalized retention offers within 48 hours.</div>
        </div>
        <div class="insight-card insight-blue">
            <div class="insight-title">🎯 Opportunity: Business KPI</div>
            <div class="insight-text">Use churn probability as a key performance indicator for customer success and account management teams to drive retention metrics.</div>
        </div>
    </div>
    ''',
    unsafe_allow_html=True,
)

st.markdown('</div>', unsafe_allow_html=True)

# Footer
st.markdown('<div style="height: 2rem;"></div>', unsafe_allow_html=True)
st.markdown(
    '''
    <div style="text-align: center; padding: 1.5rem; color: #94a3b8; font-size: 0.9rem; border-top: 1px solid rgba(226, 232, 240, 0.3);">
        <div>🔒 Telecom Customer Churn Analytics Platform | Powered by Machine Learning</div>
        <div style="margin-top: 0.5rem;">Data-driven insights for customer retention and business growth</div>
    </div>
    ''',
    unsafe_allow_html=True,
)
