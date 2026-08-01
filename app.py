import streamlit as st
from utils.ui import load_css
from utils.data_loader import load_data
from utils.analytics import (
    get_total_screen_time,
    get_most_used_app,
    get_daily_screen_time,
    get_category_summary,
)
from utils.gemini import get_ai_coaching


st.set_page_config(
    page_title="Life-OS",
    page_icon="📱",
    layout="wide"
)

load_css()

# ---------- Session State ----------

if "ai_response" not in st.session_state:
    st.session_state.ai_response = None

# ---------------- Load Data ---------------- #

df = load_data()

# ---------------- Sidebar ---------------- #

st.sidebar.markdown(
    f"""
<div style="
background:linear-gradient(135deg,#2563EB,#3B82F6);
padding:18px;
border-radius:18px;
text-align:center;
margin-bottom:20px;
box-shadow:0 10px 25px rgba(37,99,235,.35);
">

<h2 style="
color:white;
margin:0;
font-size:28px;
font-weight:700;
">
📱 Life-OS
</h2>

<p style="
color:#DBEAFE;
font-size:15px;
margin-top:8px;
margin-bottom:8px;
">
Wellbeing Dashboard
</p>

<div style="
background:rgba(255,255,255,.15);
padding:14px;
border-radius:14px;
margin-top:12px;
backdrop-filter:blur(8px);
">

<p style="
margin:0;
font-size:13px;
color:#DBEAFE;
font-weight:600;
">
🟢 System Status
</p>

<p style="
margin-top:6px;
margin-bottom:0;
font-size:18px;
font-weight:700;
color:white;
">
Ready
</p>

</div>

</div>
""",
unsafe_allow_html=True
)


st.sidebar.markdown(
    f"""
<h3 style="
color:#E5E7EB;
font-size:22px;
font-weight:600;
margin-bottom:14px;
text-align:center;
">
⚙️ Dashboard Controls
</h3>
""",
    unsafe_allow_html=True
)

left, center, right = st.sidebar.columns([0.1, 0.8, 0.1])

with center:
    selected_date = st.selectbox(
        "📅 Select a Day",
        sorted(df["Date"].unique())
    )

    daily_goal = st.slider(
        "🎯 Daily Goal (Minutes)",
        min_value=60,
        max_value=600,
        value=300,
        step=30
    )


current_state = (selected_date, daily_goal)

if "last_state" not in st.session_state:
    st.session_state.last_state = current_state

elif st.session_state.last_state != current_state:
    st.session_state.ai_response = None
    st.session_state.last_state = current_state


# ---------------- Data Processing ---------------- #

filtered_df = df[df["Date"] == selected_date]

total_screen_time = get_total_screen_time(filtered_df)
most_used_app = get_most_used_app(filtered_df)
goal_difference = total_screen_time - daily_goal

# ---------------- System Status ---------------- #

daily_screen_time = get_daily_screen_time(df)
category_summary = get_category_summary(filtered_df)

st.sidebar.divider()

# ---------------- Header ---------------- #

from datetime import datetime

st.title("📱 Life-OS Dashboard")
st.markdown(
    """
<p style="text-align:center; font-size:18px; color:gray;">
    Monitor your digital wellbeing with AI-powered insights.
</p>
""",
    unsafe_allow_html=True
)

formatted_date = datetime.strptime(
    str(selected_date),
    "%Y-%m-%d"
).strftime("%d %B %Y")

st.markdown(
    f"""
<div style="text-align:center; margin-bottom:25px;">
    <div style="
        display:inline-block;
        padding:8px 16px;
        border-radius:25px;
        background:#2563EB;
        color:white;
        font-weight:600;
    ">
        📅 {formatted_date}
    </div>
</div>
""",
    unsafe_allow_html=True
)
st.divider()

# ---------------- KPI Cards ---------------- #

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "📱 Total Screen Time",
        f"{total_screen_time} min"
    )

with col2:
    st.metric(
        "🏆 Most Used App",
        most_used_app
    )

with col3:
    st.metric(
        "🎯 Goal Status",
        f"{daily_goal} min",
        delta=f"{goal_difference} min",
        delta_color="inverse"
    )

st.markdown("<br>", unsafe_allow_html=True)

# ---------------- Trend Chart ---------------- #

st.markdown("---")

st.markdown(
    """
<h2 style="text-align:center;">
📈 Screen Time Analytics
</h2>
""",
    unsafe_allow_html=True
)

st.markdown(
    """
<p style="text-align:center; color:gray; font-size:18px;">
Track your screen usage over the last 14 days.
</p>
""",
    unsafe_allow_html=True
)

left, center, right = st.columns([1, 8, 1])

with center:
    st.line_chart(
        daily_screen_time,
        use_container_width=True
    )

# ---------------- Daily Data ---------------- #
st.markdown("---")

st.markdown(
    """
<h2 style="text-align:center;">
📋 Daily App Usage
</h2>
""",
    unsafe_allow_html=True
)

st.markdown(
    """
<p style="text-align:center; color:gray; font-size:18px;">
Detailed breakdown of today's application usage.
</p>
""",
    unsafe_allow_html=True
)

left, center, right = st.columns([1, 8, 1])

with center:

    display_df = filtered_df.sort_values(
        by="Minutes_Used",
        ascending=False
    )

    max_minutes = display_df["Minutes_Used"].max()

    for _, row in display_df.iterrows():

        st.markdown(f"### 📱 {row['App_Name']}")

        col1, col2 = st.columns([4,1])

        with col1:
            st.caption(row["Category"])
            st.progress(row["Minutes_Used"] / max_minutes)

        with col2:
            st.metric(
                "Usage",
                f"{row['Minutes_Used']} min"
            )

        st.markdown("<br>", unsafe_allow_html=True)

# ---------------- AI Coach ---------------- #

st.markdown("---")

st.markdown(
    """
<div class="section-card">

<h2 style="
text-align:center;
margin-bottom:12px;
color:#1F2937;
font-weight:700;
">
🤖 AI Productivity Coach
</h2>

<p style="
text-align:center;
color:#374151;
font-size:18px;
margin-bottom:25px;
font-weight:500;
">
Get personalized wellbeing recommendations based on today's screen usage.
</p>

</div>
""",
unsafe_allow_html=True
)

left, center, right = st.columns([2, 4, 2])

with center:

    if st.button("✨ Generate AI Advice", use_container_width=True):
        with st.spinner("Analyzing your screen habits..."):
            st.session_state.ai_response = get_ai_coaching(category_summary)

    if st.session_state.ai_response is not None:

        st.markdown("### 💡 AI Recommendations")

        if total_screen_time <= daily_goal:
            st.info(st.session_state.ai_response)
        else:
            st.warning(st.session_state.ai_response)


st.markdown("---")

st.markdown(
    """
<div style="text-align:center; opacity:0.7; padding:20px;">
    <h4>📱 Life-OS Dashboard</h4>
    <p>Built with ❤️ using Streamlit, Pandas & Gemini AI</p>
</div>
""",
    unsafe_allow_html=True
)