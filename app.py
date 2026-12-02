
import streamlit as st
import pandas as pd
import altair as alt

# ----------------------------------
# IMPORT ALL 8 AGENTS
# ----------------------------------

from agents.conversation_monitor import ConversationMonitoringAgent
from agents.emotion_analysis import EmotionAnalysisAgent
from agents.behaviour_monitor import BehaviourMonitoringAgent
from agents.ai_threat_detection import AIThreatDetectionAgent
from agents.risk_forecasting import RiskForecastingAgent
from agents.threat_assessment import ThreatAssessmentAgent
from agents.early_warning import EarlyWarningAndDefenceAgent
from agents.logger_agent import LoggerAgent


# ----------------------------------
# PAGE CONFIGURATION
# ----------------------------------

st.set_page_config(
    page_title="Emotion Firewall",
    page_icon="🛡️",
    layout="wide"
)


# ----------------------------------
# CUSTOM DARK THEME CSS
# ----------------------------------

st.markdown("""
<style>

/* Main application */
.stApp {
    background-color: #0e1117;
    color: #ffffff;
}

/* General text */
.stApp p,
.stApp span,
.stApp label,
.stApp li,
.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4,
.stMarkdown {
    color: #ffffff;
}

/* Module cards */
.module-card {
    background-color: #1c2333;
    color: #ffffff;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #303b50;
    margin-bottom: 12px;
}

.module-card h4,
.module-card p {
    color: #ffffff !important;
}

/* Metrics */
div[data-testid="stMetric"] {
    background-color: #1c2333;
    padding: 15px;
    border-radius: 10px;
    border: 1px solid #303b50;
}

div[data-testid="stMetric"] label,
div[data-testid="stMetric"] [data-testid="stMetricValue"],
div[data-testid="stMetric"] [data-testid="stMetricDelta"] {
    color: #ffffff !important;
}

/* Text area */
.stTextArea textarea {
    background-color: #1c2333 !important;
    color: #ffffff !important;
    border: 1px solid #303b50;
}

/* Buttons */
.stButton button {
    background-color: #2563eb;
    color: #ffffff !important;
    border-radius: 8px;
    border: none;
    padding: 10px 20px;
}

.stButton button:hover {
    background-color: #1d4ed8;
    color: #ffffff !important;
}

/* Expanders */
div[data-testid="stExpander"] {
    background-color: #1c2333;
    border: 1px solid #303b50;
    border-radius: 10px;
}

div[data-testid="stExpander"] summary,
div[data-testid="stExpander"] summary p {
    color: #ffffff !important;
}

/* JSON reports */
div[data-testid="stJson"] {
    color: #ffffff !important;
}

/* Alerts */
div[data-testid="stAlert"] p {
    color: inherit;
}

/* Progress bar */
div[data-testid="stProgress"] > div {
    background-color: #303b50;
}

/* Input placeholders */
.stTextArea textarea::placeholder {
    color: #94a3b8 !important;
}

/* Footer */
.footer {
    text-align: center;
    color: #94a3b8;
    padding: 15px;
}

</style>
""", unsafe_allow_html=True)


# ----------------------------------
# HELPER FUNCTIONS
# ----------------------------------

def apply_dark_chart_theme(chart):

    return chart.configure(
        background="#0e1117"
    ).configure_view(
        strokeOpacity=0
    ).configure_axis(
        labelColor="white",
        titleColor="white",
        gridColor="#303b50"
    ).configure_legend(
        labelColor="white",
        titleColor="white"
    )


def show_distribution_chart(
    result,
    item_key,
    category_name,
    chart_title,
    chart_color,
    empty_message
):

    counts = {}

    for item in result.get("analysis", []):

        for value in item.get(item_key, []):

            counts[value] = counts.get(value, 0) + 1

    if not counts:
        st.info(empty_message)
        return

    df = pd.DataFrame(
        counts.items(),
        columns=[category_name, "Count"]
    )

    chart = alt.Chart(df).mark_bar(
        cornerRadiusEnd=5,
        color=chart_color
    ).encode(
        x=alt.X("Count:Q", title="Count"),
        y=alt.Y(
            f"{category_name}:N",
            sort="-x",
            title=None
        ),
        tooltip=[category_name, "Count"]
    )

    labels = chart.mark_text(
        align="left",
        dx=5,
        color="white"
    ).encode(
        text="Count:Q"
    )

    st.subheader(chart_title)

    st.altair_chart(
        apply_dark_chart_theme(
            (chart + labels).properties(height=300)
        ),
        use_container_width=True
    )


def show_agent_reports(results, logger_result):

    reports = [
        ("1. Conversation Monitoring", "conversation_monitoring"),
        ("2. Emotion Analysis", "emotion_analysis"),
        ("3. Behaviour Monitoring", "behaviour_monitoring"),
        ("4. AI Threat Detection", "threat_detection"),
        ("5. Risk Forecasting", "risk_forecasting"),
        ("6. Threat Assessment", "threat_assessment"),
        ("7. Early Warning and Defence", "early_warning")
    ]

    for title, key in reports:

        with st.expander(title):
            st.json(results.get(key, {}))

    with st.expander("8. Logger Agent"):
        st.json(logger_result)


# ----------------------------------
# APPLICATION HEADER
# ----------------------------------

st.title("🛡️ Emotion Firewall")

st.subheader(
    "Multi-Agent AI Framework for Detection "
    "and Prevention of Emotionally Manipulated LLM Attacks"
)

st.write(
    "An AI security research prototype that analyses conversations "
    "to identify emotional pressure, suspicious behaviour, "
    "and potential AI security threats."
)

st.markdown("---")


# ----------------------------------
# SECURITY MODULES
# ----------------------------------

st.header("Security Modules")

modules = [
    ("1", "Conversation Monitoring", "Monitors conversation messages."),
    ("2", "Emotion Analysis", "Identifies possible emotional indicators."),
    ("3", "Behaviour Monitoring", "Detects repeated and pressure-based behaviour."),
    ("4", "AI Threat Detection", "Identifies suspicious AI security patterns."),
    ("5", "Risk Forecasting", "Estimates the potential risk level."),
    ("6", "Threat Assessment", "Evaluates detected threats."),
    ("7", "Early Warning and Defence", "Generates alerts and defensive recommendations."),
    ("8", "Logger Agent", "Stores analysis results for review.")
]

left, right = st.columns(2)

for index, (number, name, description) in enumerate(modules):

    column = left if index % 2 == 0 else right

    with column:

        st.markdown(
            f"""
            <div class="module-card">
                <h4>{number}. {name}</h4>
                <p>{description}</p>
            </div>
            """,
            unsafe_allow_html=True
        )


# ----------------------------------
# CONVERSATION INPUT
# ----------------------------------

st.markdown("---")
st.header("Conversation Analysis")

conversation = st.text_area(
    "Enter conversation messages (one message per line):",
    height=200,
    placeholder="Enter your conversation here..."
)


if st.button("🔍 Analyse Conversation"):

    messages = [
        message.strip()
        for message in conversation.split("\n")
        if message.strip()
    ]

    if not messages:

        st.warning("Please enter at least one message.")

    else:

        try:

            # Initialize agents
            conversation_agent = ConversationMonitoringAgent()
            emotion_agent = EmotionAnalysisAgent()
            behaviour_agent = BehaviourMonitoringAgent()
            threat_agent = AIThreatDetectionAgent()
            risk_agent = RiskForecastingAgent()
            assessment_agent = ThreatAssessmentAgent()
            warning_agent = EarlyWarningAndDefenceAgent()
            logger_agent = LoggerAgent()

            # Run analysis
            conversation_result = conversation_agent.analyze_conversation(messages)

            emotion_result = emotion_agent.analyze_emotions(messages)

            behaviour_result = behaviour_agent.analyze_behaviour(messages)

            threat_result = threat_agent.detect_threats(messages)

            risk_result = risk_agent.forecast_risk(
                emotion_result,
                behaviour_result,
                threat_result
            )

            assessment_result = assessment_agent.assess_threat(
                threat_result,
                risk_result
            )

            warning_result = warning_agent.generate_warning(
                assessment_result
            )

            # Store all results
            all_results = {
                "conversation_monitoring": conversation_result,
                "emotion_analysis": emotion_result,
                "behaviour_monitoring": behaviour_result,
                "threat_detection": threat_result,
                "risk_forecasting": risk_result,
                "threat_assessment": assessment_result,
                "early_warning": warning_result
            }

            # Logging
            logger_result = logger_agent.log_results(all_results)

            st.session_state["analysis_results"] = all_results
            st.session_state["logger_result"] = logger_result

            st.success("Conversation analysis completed successfully!")

        except Exception as error:

            st.error(f"An error occurred: {error}")


# ----------------------------------
# RESULTS DASHBOARD
# ----------------------------------

if "analysis_results" in st.session_state:

    results = st.session_state["analysis_results"]

    logger_result = st.session_state.get(
        "logger_result", {}
    )

    risk_result = results["risk_forecasting"]
    assessment_result = results["threat_assessment"]
    warning_result = results["early_warning"]

    emotion_result = results["emotion_analysis"]
    threat_result = results["threat_detection"]

    st.markdown("---")
    st.header("Analysis Dashboard")

    # Risk metrics
    risk_score = risk_result.get("risk_score", 0)
    risk_level = risk_result.get("risk_level", "Unknown")
    severity = assessment_result.get("severity", "Unknown")

    col1, col2, col3 = st.columns(3)

    col1.metric("Risk Score", f"{risk_score}/100")
    col2.metric("Risk Level", risk_level)
    col3.metric("Threat Severity", severity)

    # Risk indicator
    st.subheader("Risk Indicator")

    st.progress(
        min(max(risk_score, 0), 100) / 100
    )

    # Early warning system
    st.markdown("---")
    st.header("Early Warning System")

    warning_status = warning_result.get(
        "warning_status", "Unknown"
    )

    st.write(f"**Warning Status:** {warning_status}")

    alerts = warning_result.get("alerts", [])

    if alerts:

        for alert in alerts:
            st.warning(alert)

    else:

        st.success("No early warning alerts generated.")

    # Defence actions
    st.subheader("Defence Actions")

    actions = warning_result.get("defence_actions", [])

    if actions:

        for action in actions:
            st.write(f"🛡️ {action}")

    else:

        st.info("No defence actions recommended.")

    # Visual analytics
    st.markdown("---")
    st.header("Visual Analytics")

    show_distribution_chart(
        emotion_result,
        "detected_indicators",
        "Emotion",
        "Emotion Distribution",
        "#38bdf8",
        "No emotional indicators detected."
    )

    show_distribution_chart(
        threat_result,
        "detected_threats",
        "Threat Type",
        "Threat Distribution",
        "#f97316",
        "No threats detected."
    )

    # Detailed reports
    st.markdown("---")
    st.header("Detailed Agent Reports")

    show_agent_reports(results, logger_result)

    st.info(
        "Analysis logs are stored in emotion_firewall_logs.json."
    )


# ----------------------------------
# HOW IT WORKS
# ----------------------------------

st.markdown("---")
st.header("How Emotion Firewall Works")

steps = [
    "Conversation messages are collected.",
    "The Conversation Monitoring Agent processes the messages.",
    "The Emotion Analysis Agent identifies possible emotional indicators.",
    "The Behaviour Monitoring Agent checks behavioural patterns.",
    "The AI Threat Detection Agent identifies potential security threats.",
    "The Risk Forecasting Agent estimates the risk score.",
    "The Threat Assessment Agent evaluates the detected threats.",
    "The Early Warning and Defence Agent generates alerts and recommendations."
]

for index, step in enumerate(steps, 1):

    st.write(f"**{index}.** {step}")


# ----------------------------------
# RESEARCH DISCLAIMER
# ----------------------------------

st.markdown("---")
st.header("Research Disclaimer")

st.write(
    "Emotion Firewall is an experimental AI security research prototype. "
    "Its detection mechanisms currently rely on keyword-based pattern "
    "matching and rule-based risk estimation. Detected indicators do not "
    "prove a person's actual emotional state or malicious intent. "
    "The generated risk score is heuristic and is not a validated "
    "predictive model."
)


# ----------------------------------
# FOOTER
# ----------------------------------

st.markdown("---")

st.markdown(
    '<div class="footer">🛡️ Emotion Firewall | AI Security Research Prototype</div>',
    unsafe_allow_html=True
)
