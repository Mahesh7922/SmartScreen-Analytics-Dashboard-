import streamlit as st
import streamlit.components.v1 as components
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# ─────────────────────────────────────────────────────────────────────────────
# Page Config
# ─────────────────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="📱 SmartScreen Analytics",
    page_icon="📱",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────────────────────────────────────
# Global CSS – midnight dark theme with vibrant accents
# ─────────────────────────────────────────────────────────────────────────────
GLOBAL_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;900&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif !important;
    background-color: #0a0e1a !important;
    color: #e8eaf6 !important;
}
.stApp { background-color: #0a0e1a !important; }
.main .block-container { padding-top: 1.5rem; padding-bottom: 2rem; }

section[data-testid="stSidebar"] > div:first-child {
    background: #111827 !important;
    border-right: 1px solid #1f2d4a;
}

/* Page title */
.page-title {
    font-size: 2rem;
    font-weight: 900;
    background: linear-gradient(90deg, #00d4ff, #bf5af2 60%, #ff6b6b);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: .2rem;
    line-height: 1.2;
}
.page-subtitle {
    color: #8892a4;
    font-size: .9rem;
    margin-bottom: 1.5rem;
}

/* Section headers */
.section-header {
    font-size: 1.1rem;
    font-weight: 700;
    color: #00d4ff;
    border-left: 3px solid #00d4ff;
    padding-left: .6rem;
    margin: 1.4rem 0 .8rem;
    letter-spacing: .02em;
}

.fancy-divider {
    border: none;
    height: 1px;
    background: linear-gradient(90deg, transparent, #1f2d4a, transparent);
    margin: 1.5rem 0;
}

/* Streamlit widgets */
div[data-baseweb="select"] > div { background-color: #141c2e !important; border-color: #1f2d4a !important; }
div[data-testid="stMultiSelect"] span[data-baseweb="tag"] { background-color: #00d4ff !important; color: #000 !important; }

/* Scrollbar */
::-webkit-scrollbar { width: 6px; height: 6px; }
::-webkit-scrollbar-track { background: #111827; }
::-webkit-scrollbar-thumb { background: #1f2d4a; border-radius: 3px; }
::-webkit-scrollbar-thumb:hover { background: #00d4ff; }

/* Radio buttons / nav */
div[role="radiogroup"] label {
    background: #141c2e !important;
    border: 1px solid #1f2d4a !important;
    border-radius: 8px !important;
    margin: 3px 0 !important;
    padding: 8px 12px !important;
    cursor: pointer !important;
    font-size: .88rem !important;
    font-weight: 500 !important;
    color: #e8eaf6 !important;
    transition: all .2s !important;
}
div[role="radiogroup"] label:hover { border-color: #00d4ff !important; color: #00d4ff !important; }

/* Metric widget overrides */
[data-testid="metric-container"] {
    background: #141c2e;
    border: 1px solid #1f2d4a;
    border-radius: 12px;
    padding: 1rem 1.2rem;
}
[data-testid="metric-container"] label { color: #8892a4 !important; font-size: .78rem !important; text-transform: uppercase; letter-spacing: .05em; }
[data-testid="metric-container"] [data-testid="stMetricValue"] { color: #00d4ff; font-size: 1.8rem; font-weight: 900; }
</style>
"""
st.markdown(GLOBAL_CSS, unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# Plotly dark template (shared)
# ─────────────────────────────────────────────────────────────────────────────
PLOTLY_LAYOUT = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(14,20,34,0.95)",
    font=dict(family="Inter", color="#e8eaf6", size=12),
    title_font=dict(family="Inter", size=15, color="#e8eaf6"),
    legend=dict(bgcolor="rgba(0,0,0,0)", font=dict(color="#8892a4")),
    xaxis=dict(gridcolor="#1f2d4a", linecolor="#1f2d4a", tickfont=dict(color="#8892a4")),
    yaxis=dict(gridcolor="#1f2d4a", linecolor="#1f2d4a", tickfont=dict(color="#8892a4")),
    margin=dict(l=40, r=20, t=50, b=40),
    hoverlabel=dict(bgcolor="#111827", font_color="#e8eaf6", bordercolor="#1f2d4a"),
)

ACCENT_COLORS = ["#00d4ff", "#bf5af2", "#ff6b6b", "#39ff14", "#fbbf24", "#f472b6"]
ADDICTION_COLORS = {"None": "#8892a4", "Mild": "#00d4ff", "Moderate": "#fbbf24", "Severe": "#ff6b6b"}
STRESS_COLORS = {"Low": "#39ff14", "Medium": "#fbbf24", "High": "#ff6b6b"}
GENDER_COLORS = {"Male": "#00d4ff", "Female": "#bf5af2", "Other": "#fbbf24"}


def apply_layout(fig, title="", height=380):
    fig.update_layout(**PLOTLY_LAYOUT, title=title, height=height)
    return fig


# ─────────────────────────────────────────────────────────────────────────────
# Data loading
# ─────────────────────────────────────────────────────────────────────────────
@st.cache_data
def load_data():
    df = pd.read_csv("Smartphone_Usage_And_Addiction_Analysis_7500_Rows.csv")
    df["addiction_level"] = df["addiction_level"].fillna("None")
    df["age_group"] = pd.cut(
        df["age"], bins=[17, 21, 25, 29, 35],
        labels=["18–21", "22–25", "26–29", "30–35"]
    )
    df["total_leisure_hours"] = df["social_media_hours"] + df["gaming_hours"]
    df["screen_to_sleep_ratio"] = (df["daily_screen_time_hours"] / df["sleep_hours"]).round(2)
    df["addiction_score"] = df["addiction_level"].map({"None": 0, "Mild": 1, "Moderate": 2, "Severe": 3})
    df["stress_score"] = df["stress_level"].map({"Low": 1, "Medium": 2, "High": 3})
    return df


df_full = load_data()

# ─────────────────────────────────────────────────────────────────────────────
# Sidebar — Navigation & Global Filters
# ─────────────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="text-align:center;padding:1.2rem 0 1rem;border-bottom:1px solid #1f2d4a;margin-bottom:1rem">
        <h1 style="font-size:1.4rem;font-weight:800;background:linear-gradient(90deg,#00d4ff,#bf5af2);-webkit-background-clip:text;-webkit-text-fill-color:transparent;margin:0">📱 SmartScreen</h1>
        <p style="color:#8892a4;font-size:.78rem;margin:0">Smartphone Usage Analytics</p>
    </div>
    """, unsafe_allow_html=True)

    page = st.radio(
        "🗺️ Navigate",
        [
            "🏠 Overview & KPIs",
            "📊 Usage Patterns",
            "🧠 Addiction Analysis",
            "👥 Demographics",
            "🔗 Correlations & Insights",
        ],
    )

    st.markdown('<hr style="border:none;height:1px;background:linear-gradient(90deg,transparent,#1f2d4a,transparent);margin:1rem 0">', unsafe_allow_html=True)
    st.markdown("<small style='color:#8892a4;font-weight:600;letter-spacing:.06em'>🎛️ GLOBAL FILTERS</small>", unsafe_allow_html=True)

    age_min, age_max = int(df_full["age"].min()), int(df_full["age"].max())
    age_range = st.slider("Age Range", age_min, age_max, (age_min, age_max))

    gender_opts = df_full["gender"].unique().tolist()
    sel_gender = st.multiselect("Gender", gender_opts, default=gender_opts)

    stress_opts = ["Low", "Medium", "High"]
    sel_stress = st.multiselect("Stress Level", stress_opts, default=stress_opts)

    addiction_opts = ["None", "Mild", "Moderate", "Severe"]
    sel_addiction = st.multiselect("Addiction Level", addiction_opts, default=addiction_opts)

    n_records = st.empty()

# ─────────────────────────────────────────────────────────────────────────────
# Apply filters
# ─────────────────────────────────────────────────────────────────────────────
df = df_full[
    (df_full["age"] >= age_range[0]) &
    (df_full["age"] <= age_range[1]) &
    (df_full["gender"].isin(sel_gender if sel_gender else gender_opts)) &
    (df_full["stress_level"].isin(sel_stress if sel_stress else stress_opts)) &
    (df_full["addiction_level"].isin(sel_addiction if sel_addiction else addiction_opts))
].copy()

n_count = len(df)
n_records.markdown(
    f"<small style='color:#8892a4'>📋 **{n_count:,}** records selected</small>",
    unsafe_allow_html=True
)


# ─────────────────────────────────────────────────────────────────────────────
# Helper: KPI grid via components.html (bypasses Streamlit HTML sanitiser)
# ─────────────────────────────────────────────────────────────────────────────
def render_kpi_grid(cards: list, height: int = 130):
    """
    cards: list of dicts with keys: icon, label, value, accent, delta (optional), delta_positive (bool)
    """
    card_html_parts = []
    for c in cards:
        delta_html = ""
        if c.get("delta"):
            clr = "#39ff14" if c.get("delta_positive", True) else "#ff6b6b"
            delta_html = f'<div style="font-size:.73rem;margin-top:.3rem;color:{clr}">{c["delta"]}</div>'
        card_html_parts.append(f"""
        <div class="kpi-card" style="border-top:3px solid {c['accent']}">
            <div style="font-size:1.4rem">{c['icon']}</div>
            <div style="font-size:1.75rem;font-weight:900;color:{c['accent']};line-height:1">{c['value']}</div>
            <div style="font-size:.72rem;color:#8892a4;text-transform:uppercase;letter-spacing:.06em;margin-top:.2rem">{c['label']}</div>
            {delta_html}
        </div>""")

    all_cards = "\n".join(card_html_parts)
    html = f"""
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;700;900&display=swap" rel="stylesheet">
    <style>
      * {{ margin:0; padding:0; box-sizing:border-box; font-family:'Inter',sans-serif; }}
      body {{ background:transparent; }}
      .kpi-grid {{ display:flex; gap:12px; flex-wrap:wrap; padding:2px 0; }}
      .kpi-card {{
          flex:1; min-width:130px;
          background:#141c2e;
          border:1px solid #1f2d4a;
          border-radius:12px;
          padding:12px 16px;
          box-shadow:0 8px 24px rgba(0,0,0,.5);
          transition:transform .2s,box-shadow .2s;
      }}
      .kpi-card:hover {{ transform:translateY(-2px); box-shadow:0 14px 36px rgba(0,0,0,.65); }}
    </style>
    <div class="kpi-grid">{all_cards}</div>
    """
    components.html(html, height=height, scrolling=False)


def section(text: str):
    st.markdown(f'<div class="section-header">{text}</div>', unsafe_allow_html=True)


# ═════════════════════════════════════════════════════════════════════════════
# PAGE 1: Overview & KPIs
# ═════════════════════════════════════════════════════════════════════════════
if page == "🏠 Overview & KPIs":
    st.markdown('<div class="page-title">📱 SmartScreen Analytics</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-subtitle">A 360° view of smartphone usage, habits, and addiction patterns across 7,500 users</div>', unsafe_allow_html=True)

    avg_screen = df["daily_screen_time_hours"].mean()
    addiction_rate = df["addicted_label"].mean() * 100
    avg_sleep = df["sleep_hours"].mean()
    avg_notif = df["notifications_per_day"].mean()
    avg_apps = df["app_opens_per_day"].mean()
    severe_pct = (df["addiction_level"] == "Severe").mean() * 100

    render_kpi_grid([
        {"icon": "⏱️", "label": "Avg Daily Screen Time", "value": f"{avg_screen:.1f} hrs", "accent": "#00d4ff"},
        {"icon": "🧠", "label": "Addiction Rate",         "value": f"{addiction_rate:.1f}%",  "accent": "#ff6b6b"},
        {"icon": "😴", "label": "Avg Sleep Hours",        "value": f"{avg_sleep:.1f} hrs",     "accent": "#bf5af2"},
        {"icon": "🔔", "label": "Avg Notifications/Day",  "value": f"{avg_notif:.0f}",          "accent": "#fbbf24"},
        {"icon": "📲", "label": "Avg App Opens/Day",      "value": f"{avg_apps:.0f}",           "accent": "#39ff14"},
        {"icon": "🔥", "label": "Severe Addiction",       "value": f"{severe_pct:.1f}%",        "accent": "#f472b6"},
    ], height=130)

    avg_social = df["social_media_hours"].mean()
    avg_gaming = df["gaming_hours"].mean()
    avg_work = df["work_study_hours"].mean()
    avg_weekend = df["weekend_screen_time"].mean()
    high_stress_pct = (df["stress_level"] == "High").mean() * 100
    impact_pct = (df["academic_work_impact"] == "Yes").mean() * 100

    render_kpi_grid([
        {"icon": "📱", "label": "Avg Social Media",    "value": f"{avg_social:.1f} hrs", "accent": "#00d4ff"},
        {"icon": "🎮", "label": "Avg Gaming",          "value": f"{avg_gaming:.1f} hrs", "accent": "#bf5af2"},
        {"icon": "💼", "label": "Avg Work/Study",      "value": f"{avg_work:.1f} hrs",   "accent": "#39ff14"},
        {"icon": "📅", "label": "Avg Weekend Screen",  "value": f"{avg_weekend:.1f} hrs","accent": "#fbbf24"},
        {"icon": "😰", "label": "High Stress Users",   "value": f"{high_stress_pct:.1f}%","accent": "#ff6b6b"},
        {"icon": "📉", "label": "Academic Impact",     "value": f"{impact_pct:.1f}%",    "accent": "#f472b6"},
    ], height=130)

    st.markdown('<hr class="fancy-divider">', unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1.2, 1, 1])

    with col1:
        section("📊 Addiction Level Distribution")
        add_counts = df["addiction_level"].value_counts().reset_index()
        add_counts.columns = ["Addiction Level", "Count"]
        order = ["None", "Mild", "Moderate", "Severe"]
        add_counts["Addiction Level"] = pd.Categorical(add_counts["Addiction Level"], categories=order, ordered=True)
        add_counts = add_counts.sort_values("Addiction Level")
        colors_list = [ADDICTION_COLORS.get(x, "#8892a4") for x in add_counts["Addiction Level"]]
        fig = go.Figure(go.Pie(
            labels=add_counts["Addiction Level"], values=add_counts["Count"],
            hole=0.55,
            marker=dict(colors=colors_list, line=dict(color="#0a0e1a", width=2)),
            textinfo="label+percent",
            textfont=dict(color="#e8eaf6", size=11),
            hovertemplate="<b>%{label}</b><br>Users: %{value:,}<br>Share: %{percent}<extra></extra>",
        ))
        fig.add_annotation(text=f"<b>{len(df):,}</b><br>Users",
                           x=0.5, y=0.5, showarrow=False,
                           font=dict(size=14, color="#e8eaf6"),
                           xref="paper", yref="paper")
        apply_layout(fig, height=340)
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        section("😰 Stress Level Breakdown")
        stress_counts = df["stress_level"].value_counts().reindex(["Low", "Medium", "High"]).reset_index()
        stress_counts.columns = ["Stress Level", "Count"]
        colors_s = [STRESS_COLORS[x] for x in stress_counts["Stress Level"]]
        fig2 = go.Figure(go.Bar(
            x=stress_counts["Stress Level"], y=stress_counts["Count"],
            marker=dict(color=colors_s, line=dict(color="#0a0e1a", width=1)),
            text=stress_counts["Count"], textposition="outside",
            textfont=dict(color="#e8eaf6"),
            hovertemplate="<b>%{x}</b><br>Count: %{y:,}<extra></extra>",
        ))
        apply_layout(fig2, height=340)
        fig2.update_layout(showlegend=False)
        st.plotly_chart(fig2, use_container_width=True)

    with col3:
        section("👥 Gender Split")
        gender_counts = df["gender"].value_counts().reset_index()
        gender_counts.columns = ["Gender", "Count"]
        colors_g = [GENDER_COLORS.get(g, "#8892a4") for g in gender_counts["Gender"]]
        fig3 = go.Figure(go.Pie(
            labels=gender_counts["Gender"], values=gender_counts["Count"],
            hole=0.5,
            marker=dict(colors=colors_g, line=dict(color="#0a0e1a", width=2)),
            textinfo="label+percent",
            textfont=dict(color="#e8eaf6", size=11),
            hovertemplate="<b>%{label}</b><br>Users: %{value:,}<extra></extra>",
        ))
        apply_layout(fig3, height=340)
        st.plotly_chart(fig3, use_container_width=True)

    section("⏱️ Daily Screen Time Distribution")
    fig4 = go.Figure()
    fig4.add_trace(go.Histogram(
        x=df["daily_screen_time_hours"], nbinsx=50,
        marker=dict(color="#00d4ff", opacity=0.8, line=dict(color="#0a0e1a", width=0.5)),
        hovertemplate="Range: %{x}<br>Count: %{y:,}<extra></extra>",
    ))
    fig4.add_vline(x=avg_screen, line_dash="dash", line_color="#ff6b6b",
                   annotation_text=f"Mean: {avg_screen:.1f}h",
                   annotation_font_color="#ff6b6b")
    apply_layout(fig4, height=270)
    fig4.update_layout(bargap=0.05, showlegend=False)
    fig4.update_xaxes(title_text="Daily Screen Time (hours)", title_font_color="#8892a4")
    fig4.update_yaxes(title_text="Number of Users", title_font_color="#8892a4")
    st.plotly_chart(fig4, use_container_width=True)

# ═════════════════════════════════════════════════════════════════════════════
# PAGE 2: Usage Patterns
# ═════════════════════════════════════════════════════════════════════════════
elif page == "📊 Usage Patterns":
    st.markdown('<div class="page-title">📊 Usage Patterns</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-subtitle">Deep-dive into how users spend their screen time across activities</div>', unsafe_allow_html=True)

    col_f1, col_f2 = st.columns(2)
    with col_f1:
        screen_min = float(df["daily_screen_time_hours"].min())
        screen_max = float(df["daily_screen_time_hours"].max())
        screen_range = st.slider("Filter by Daily Screen Time (hrs)", screen_min, screen_max,
                                 (screen_min, screen_max), step=0.5)
    with col_f2:
        show_by = st.selectbox("Break down by", ["gender", "stress_level", "addiction_level", "academic_work_impact"])

    df_u = df[(df["daily_screen_time_hours"] >= screen_range[0]) & (df["daily_screen_time_hours"] <= screen_range[1])].copy()

    section("🕒 Average Time per Activity Type")
    activities = {
        "Social Media": df_u["social_media_hours"].mean(),
        "Gaming":       df_u["gaming_hours"].mean(),
        "Work / Study": df_u["work_study_hours"].mean(),
    }
    act_df = pd.DataFrame({"Activity": list(activities.keys()), "Hours": list(activities.values())})
    fig_act = go.Figure(go.Bar(
        y=act_df["Activity"], x=act_df["Hours"], orientation="h",
        marker=dict(color=["#00d4ff", "#bf5af2", "#39ff14"], line=dict(color="#0a0e1a", width=1)),
        text=[f"{v:.2f} hrs" for v in act_df["Hours"]],
        textposition="outside", textfont=dict(color="#e8eaf6"),
        hovertemplate="<b>%{y}</b><br>Avg: %{x:.2f} hrs<extra></extra>",
    ))
    apply_layout(fig_act, height=220)
    fig_act.update_layout(showlegend=False)
    st.plotly_chart(fig_act, use_container_width=True)

    color_map_by = {
        "gender": GENDER_COLORS,
        "stress_level": STRESS_COLORS,
        "addiction_level": ADDICTION_COLORS,
        "academic_work_impact": {"Yes": "#ff6b6b", "No": "#39ff14"},
    }

    section(f"📦 Screen Time Distribution by {show_by.replace('_',' ').title()}")
    col1, col2 = st.columns(2)
    with col1:
        fig_box = px.box(df_u, x=show_by, y="daily_screen_time_hours", color=show_by,
                         color_discrete_map=color_map_by.get(show_by, {}), points="outliers",
                         labels={"daily_screen_time_hours": "Screen Time (hrs)", show_by: show_by.replace("_", " ").title()})
        apply_layout(fig_box, "Daily Screen Time", height=360)
        fig_box.update_layout(showlegend=False)
        st.plotly_chart(fig_box, use_container_width=True)
    with col2:
        fig_box2 = px.box(df_u, x=show_by, y="weekend_screen_time", color=show_by,
                          color_discrete_map=color_map_by.get(show_by, {}), points="outliers",
                          labels={"weekend_screen_time": "Screen Time (hrs)", show_by: show_by.replace("_", " ").title()})
        apply_layout(fig_box2, "Weekend Screen Time", height=360)
        fig_box2.update_layout(showlegend=False)
        st.plotly_chart(fig_box2, use_container_width=True)

    section("📅 Average Activity Hours by Age Group")
    age_agg = df_u.groupby("age_group", observed=True)[["social_media_hours", "gaming_hours", "work_study_hours"]].mean().reset_index()
    fig_stack = go.Figure()
    for col_name, color, pretty in zip(
        ["social_media_hours", "gaming_hours", "work_study_hours"],
        ["#00d4ff", "#bf5af2", "#39ff14"],
        ["Social Media", "Gaming", "Work/Study"]
    ):
        fig_stack.add_trace(go.Bar(
            name=pretty, x=age_agg["age_group"].astype(str), y=age_agg[col_name],
            marker_color=color,
            hovertemplate=f"<b>{pretty}</b><br>Age: %{{x}}<br>Avg: %{{y:.2f}} hrs<extra></extra>",
        ))
    fig_stack.update_layout(barmode="stack")
    apply_layout(fig_stack, height=340)
    st.plotly_chart(fig_stack, use_container_width=True)

    col3, col4 = st.columns(2)
    with col3:
        section("📆 Weekday vs Weekend Screen Time")
        scatter_fig = px.scatter(
            df_u.sample(min(1500, len(df_u)), random_state=42),
            x="daily_screen_time_hours", y="weekend_screen_time",
            color=show_by, color_discrete_map=color_map_by.get(show_by, {}),
            opacity=0.65, trendline="ols",
            labels={"daily_screen_time_hours": "Weekday Screen (hrs)", "weekend_screen_time": "Weekend Screen (hrs)"},
        )
        apply_layout(scatter_fig, "Weekday vs Weekend", height=360)
        st.plotly_chart(scatter_fig, use_container_width=True)
    with col4:
        section("🔔 Notifications vs App Opens")
        fig_notif = px.scatter(
            df_u.sample(min(1500, len(df_u)), random_state=1),
            x="notifications_per_day", y="app_opens_per_day",
            color=show_by, color_discrete_map=color_map_by.get(show_by, {}),
            opacity=0.65,
            labels={"notifications_per_day": "Notifications/Day", "app_opens_per_day": "App Opens/Day"},
        )
        apply_layout(fig_notif, "Notifications vs App Opens", height=360)
        st.plotly_chart(fig_notif, use_container_width=True)

    section("😴 Sleep Hours by Age Group & Addiction")
    violin_fig = px.violin(df_u, x="age_group", y="sleep_hours",
                           color="addiction_level", color_discrete_map=ADDICTION_COLORS,
                           box=True, points=False,
                           labels={"sleep_hours": "Sleep Hours", "age_group": "Age Group", "addiction_level": "Addiction Level"},
                           category_orders={"addiction_level": ["None", "Mild", "Moderate", "Severe"]})
    apply_layout(violin_fig, height=390)
    st.plotly_chart(violin_fig, use_container_width=True)

# ═════════════════════════════════════════════════════════════════════════════
# PAGE 3: Addiction Analysis
# ═════════════════════════════════════════════════════════════════════════════
elif page == "🧠 Addiction Analysis":
    st.markdown('<div class="page-title">🧠 Addiction Analysis</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-subtitle">Uncovering the depth and drivers of smartphone addiction</div>', unsafe_allow_html=True)

    addicted_df = df[df["addicted_label"] == 1]
    non_addicted_df = df[df["addicted_label"] == 0]

    render_kpi_grid([
        {"icon": "🔥", "label": "Total Addicted",      "value": f"{len(addicted_df):,}",                                    "accent": "#ff6b6b"},
        {"icon": "✅", "label": "Non-Addicted",         "value": f"{len(non_addicted_df):,}",                                "accent": "#39ff14"},
        {"icon": "⏱️", "label": "Addicted Avg Screen",  "value": f"{addicted_df['daily_screen_time_hours'].mean():.1f} hrs", "accent": "#00d4ff"},
        {"icon": "😴", "label": "Addicted Avg Sleep",   "value": f"{addicted_df['sleep_hours'].mean():.1f} hrs",             "accent": "#bf5af2"},
        {"icon": "📱", "label": "Addicted Avg Social",  "value": f"{addicted_df['social_media_hours'].mean():.1f} hrs",      "accent": "#fbbf24"},
        {"icon": "🎮", "label": "Addicted Avg Gaming",  "value": f"{addicted_df['gaming_hours'].mean():.1f} hrs",            "accent": "#f472b6"},
    ], height=130)

    st.markdown('<hr class="fancy-divider">', unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        section("📊 Addiction Level by Stress")
        cross = df.groupby(["stress_level", "addiction_level"]).size().reset_index(name="count")
        cross["stress_level"] = pd.Categorical(cross["stress_level"], categories=["Low", "Medium", "High"], ordered=True)
        cross["addiction_level"] = pd.Categorical(cross["addiction_level"],
                                                   categories=["None", "Mild", "Moderate", "Severe"], ordered=True)
        cross = cross.sort_values(["stress_level", "addiction_level"])
        fig_stacked = px.bar(cross, x="stress_level", y="count", color="addiction_level",
                             color_discrete_map=ADDICTION_COLORS, barmode="stack",
                             category_orders={"addiction_level": ["None", "Mild", "Moderate", "Severe"],
                                              "stress_level": ["Low", "Medium", "High"]},
                             labels={"stress_level": "Stress Level", "count": "Users", "addiction_level": "Addiction"})
        apply_layout(fig_stacked, height=360)
        st.plotly_chart(fig_stacked, use_container_width=True)

    with col2:
        section("📈 Screen Time vs Addiction Level")
        fig_bx = px.box(df, x="addiction_level", y="daily_screen_time_hours",
                        color="addiction_level", color_discrete_map=ADDICTION_COLORS, points="outliers",
                        category_orders={"addiction_level": ["None", "Mild", "Moderate", "Severe"]},
                        labels={"daily_screen_time_hours": "Screen Time (hrs)", "addiction_level": "Addiction Level"})
        apply_layout(fig_bx, height=360)
        fig_bx.update_layout(showlegend=False)
        st.plotly_chart(fig_bx, use_container_width=True)

    section("🎯 Addicted vs Non-Addicted: Behavior Radar")
    metrics = ["daily_screen_time_hours", "social_media_hours", "gaming_hours",
               "work_study_hours", "sleep_hours", "notifications_per_day", "app_opens_per_day"]
    labels_map = {"daily_screen_time_hours": "Screen Time", "social_media_hours": "Social Media",
                  "gaming_hours": "Gaming", "work_study_hours": "Work/Study",
                  "sleep_hours": "Sleep", "notifications_per_day": "Notifications",
                  "app_opens_per_day": "App Opens"}
    max_vals = df[metrics].max()
    add_norm = (addicted_df[metrics].mean() / max_vals).tolist()
    non_norm = (non_addicted_df[metrics].mean() / max_vals).tolist() if len(non_addicted_df) > 0 else [0]*len(metrics)
    radar_labels = [labels_map[m] for m in metrics] + [labels_map[metrics[0]]]
    add_norm_c = add_norm + [add_norm[0]]
    non_norm_c = non_norm + [non_norm[0]]

    fig_radar = go.Figure()
    fig_radar.add_trace(go.Scatterpolar(r=add_norm_c, theta=radar_labels, fill="toself",
                                        name="Addicted", line=dict(color="#ff6b6b", width=2),
                                        fillcolor="rgba(255,107,107,0.2)"))
    fig_radar.add_trace(go.Scatterpolar(r=non_norm_c, theta=radar_labels, fill="toself",
                                        name="Not Addicted", line=dict(color="#39ff14", width=2),
                                        fillcolor="rgba(57,255,20,0.2)"))
    fig_radar.update_layout(**PLOTLY_LAYOUT, height=420,
                            polar=dict(bgcolor="rgba(14,20,34,0.95)",
                                       radialaxis=dict(visible=True, range=[0, 1], gridcolor="#1f2d4a",
                                                       tickfont=dict(color="#8892a4")),
                                       angularaxis=dict(gridcolor="#1f2d4a", tickfont=dict(color="#e8eaf6"))))
    st.plotly_chart(fig_radar, use_container_width=True)

    col3, col4 = st.columns(2)
    with col3:
        section("🔥 Addiction Rate by Age Group")
        age_add = df.groupby("age_group", observed=True)["addicted_label"].mean().reset_index()
        age_add["addiction_rate"] = age_add["addicted_label"] * 100
        age_add["age_group"] = age_add["age_group"].astype(str)
        fig_age = go.Figure(go.Bar(
            x=age_add["age_group"], y=age_add["addiction_rate"],
            marker=dict(color=age_add["addiction_rate"],
                        colorscale=[[0, "#39ff14"], [0.5, "#fbbf24"], [1, "#ff6b6b"]],
                        showscale=True, colorbar=dict(title="Rate %", tickfont=dict(color="#8892a4")),
                        line=dict(color="#0a0e1a", width=1)),
            text=[f"{v:.1f}%" for v in age_add["addiction_rate"]],
            textposition="outside", textfont=dict(color="#e8eaf6"),
            hovertemplate="Age: %{x}<br>Rate: %{y:.1f}%<extra></extra>",
        ))
        apply_layout(fig_age, "Addiction Rate by Age Group", height=340)
        st.plotly_chart(fig_age, use_container_width=True)

    with col4:
        section("👥 Addiction by Gender")
        gen_add = df.groupby(["gender", "addiction_level"]).size().reset_index(name="count")
        gen_add["addiction_level"] = pd.Categorical(gen_add["addiction_level"],
                                                     categories=["None", "Mild", "Moderate", "Severe"], ordered=True)
        fig_gen_add = px.bar(gen_add, x="gender", y="count", color="addiction_level",
                             color_discrete_map=ADDICTION_COLORS, barmode="group",
                             category_orders={"addiction_level": ["None", "Mild", "Moderate", "Severe"]},
                             labels={"gender": "Gender", "count": "Users", "addiction_level": "Addiction Level"})
        apply_layout(fig_gen_add, "Addiction by Gender", height=340)
        st.plotly_chart(fig_gen_add, use_container_width=True)

    section("📉 Academic / Work Impact vs Addiction Severity")
    acad_add = df.groupby(["addiction_level", "academic_work_impact"]).size().reset_index(name="count")
    acad_add["addiction_level"] = pd.Categorical(acad_add["addiction_level"],
                                                  categories=["None", "Mild", "Moderate", "Severe"], ordered=True)
    acad_add = acad_add.sort_values("addiction_level")
    fig_acad = px.bar(acad_add, x="addiction_level", y="count", color="academic_work_impact",
                      color_discrete_map={"Yes": "#ff6b6b", "No": "#39ff14"}, barmode="group",
                      labels={"addiction_level": "Addiction Level", "count": "Users",
                              "academic_work_impact": "Work Impact"},
                      category_orders={"addiction_level": ["None", "Mild", "Moderate", "Severe"]})
    apply_layout(fig_acad, height=310)
    st.plotly_chart(fig_acad, use_container_width=True)

# ═════════════════════════════════════════════════════════════════════════════
# PAGE 4: Demographics
# ═════════════════════════════════════════════════════════════════════════════
elif page == "👥 Demographics":
    st.markdown('<div class="page-title">👥 Demographics Breakdown</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-subtitle">Exploring how age, gender, and other demographics shape smartphone behaviour</div>', unsafe_allow_html=True)

    group_by_col = st.selectbox("🔍 Primary Grouping", ["gender", "age_group", "stress_level", "addiction_level"])

    section("🎂 Age Distribution")
    col1, col2 = st.columns(2)
    with col1:
        fig_age_hist = px.histogram(df, x="age", color="gender", color_discrete_map=GENDER_COLORS,
                                    barmode="overlay", opacity=0.75, nbins=18,
                                    labels={"age": "Age"})
        apply_layout(fig_age_hist, "Age Distribution by Gender", height=340)
        st.plotly_chart(fig_age_hist, use_container_width=True)

    with col2:
        age_grp_counts = df["age_group"].value_counts().sort_index().reset_index()
        age_grp_counts.columns = ["Age Group", "Count"]
        age_grp_counts["Age Group"] = age_grp_counts["Age Group"].astype(str)
        fig_age_grp = go.Figure(go.Bar(
            x=age_grp_counts["Age Group"], y=age_grp_counts["Count"],
            marker=dict(color=ACCENT_COLORS[:len(age_grp_counts)], line=dict(color="#0a0e1a", width=1)),
            text=age_grp_counts["Count"], textposition="outside", textfont=dict(color="#e8eaf6"),
            hovertemplate="Age Group: %{x}<br>Count: %{y:,}<extra></extra>",
        ))
        apply_layout(fig_age_grp, "User Count by Age Group", height=340)
        fig_age_grp.update_layout(showlegend=False)
        st.plotly_chart(fig_age_grp, use_container_width=True)

    section(f"📊 Key Metrics by {group_by_col.replace('_', ' ').title()}")
    metric_cols = ["daily_screen_time_hours", "social_media_hours", "gaming_hours",
                   "work_study_hours", "sleep_hours", "notifications_per_day"]
    grp_agg = df.groupby(group_by_col, observed=True)[metric_cols].mean().reset_index()
    grp_agg[group_by_col] = grp_agg[group_by_col].astype(str)

    color_map_g = {"gender": GENDER_COLORS, "age_group": {}, "stress_level": STRESS_COLORS, "addiction_level": ADDICTION_COLORS}
    fig_metrics = make_subplots(rows=2, cols=3,
                                 subplot_titles=["Screen Time (hrs)", "Social Media (hrs)", "Gaming (hrs)",
                                                  "Work/Study (hrs)", "Sleep (hrs)", "Notifications/Day"],
                                 vertical_spacing=0.2, horizontal_spacing=0.08)
    positions = [(1, 1), (1, 2), (1, 3), (2, 1), (2, 2), (2, 3)]
    for i, (metric, pos) in enumerate(zip(metric_cols, positions)):
        colors_use = [color_map_g.get(group_by_col, {}).get(g, ACCENT_COLORS[i % len(ACCENT_COLORS)])
                      for g in grp_agg[group_by_col]]
        fig_metrics.add_trace(go.Bar(
            x=grp_agg[group_by_col], y=grp_agg[metric],
            marker=dict(color=colors_use, line=dict(color="#0a0e1a", width=1)),
            showlegend=False,
            hovertemplate=f"%{{x}}<br>{metric}: %{{y:.2f}}<extra></extra>",
        ), row=pos[0], col=pos[1])

    fig_metrics.update_layout(**PLOTLY_LAYOUT, height=500)
    for ax in fig_metrics.layout:
        if ax.startswith("xaxis") or ax.startswith("yaxis"):
            fig_metrics.layout[ax].update(gridcolor="#1f2d4a", linecolor="#1f2d4a",
                                           tickfont=dict(color="#8892a4"))
    st.plotly_chart(fig_metrics, use_container_width=True)

    section("🌐 Gender × Stress × Addiction — Sunburst")
    sun_df = df.groupby(["gender", "stress_level", "addiction_level"]).size().reset_index(name="count")
    fig_sun = px.sunburst(sun_df, path=["gender", "stress_level", "addiction_level"],
                          values="count", color="addiction_level",
                          color_discrete_map=ADDICTION_COLORS)
    fig_sun.update_traces(textfont=dict(color="#e8eaf6"))
    apply_layout(fig_sun, height=480)
    st.plotly_chart(fig_sun, use_container_width=True)

    section(f"🔔 Notifications & App Opens by {group_by_col.replace('_', ' ').title()}")
    col3, col4 = st.columns(2)
    with col3:
        notif_grp = df.groupby(group_by_col, observed=True)["notifications_per_day"].mean().reset_index()
        notif_grp[group_by_col] = notif_grp[group_by_col].astype(str)
        fig_notif2 = px.bar(notif_grp, x=group_by_col, y="notifications_per_day",
                            color=group_by_col, color_discrete_map=color_map_g.get(group_by_col, {}),
                            labels={"notifications_per_day": "Avg Notifications/Day",
                                    group_by_col: group_by_col.replace("_", " ").title()})
        apply_layout(fig_notif2, "Avg Notifications per Day", height=320)
        fig_notif2.update_layout(showlegend=False)
        st.plotly_chart(fig_notif2, use_container_width=True)
    with col4:
        apps_grp = df.groupby(group_by_col, observed=True)["app_opens_per_day"].mean().reset_index()
        apps_grp[group_by_col] = apps_grp[group_by_col].astype(str)
        fig_apps2 = px.bar(apps_grp, x=group_by_col, y="app_opens_per_day",
                           color=group_by_col, color_discrete_map=color_map_g.get(group_by_col, {}),
                           labels={"app_opens_per_day": "Avg App Opens/Day",
                                   group_by_col: group_by_col.replace("_", " ").title()})
        apply_layout(fig_apps2, "Avg App Opens per Day", height=320)
        fig_apps2.update_layout(showlegend=False)
        st.plotly_chart(fig_apps2, use_container_width=True)

# ═════════════════════════════════════════════════════════════════════════════
# PAGE 5: Correlations & Insights
# ═════════════════════════════════════════════════════════════════════════════
elif page == "🔗 Correlations & Insights":
    st.markdown('<div class="page-title">🔗 Correlations & Insights</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-subtitle">Statistical relationships and hidden patterns across all variables</div>', unsafe_allow_html=True)

    num_cols = ["age", "daily_screen_time_hours", "social_media_hours", "gaming_hours",
                "work_study_hours", "sleep_hours", "notifications_per_day",
                "app_opens_per_day", "weekend_screen_time", "addiction_score",
                "stress_score", "screen_to_sleep_ratio", "addicted_label"]
    pretty_labels = {
        "age": "Age", "daily_screen_time_hours": "Screen Time",
        "social_media_hours": "Social Media", "gaming_hours": "Gaming",
        "work_study_hours": "Work/Study", "sleep_hours": "Sleep",
        "notifications_per_day": "Notifications", "app_opens_per_day": "App Opens",
        "weekend_screen_time": "Weekend Screen", "addiction_score": "Addiction Score",
        "stress_score": "Stress Score", "screen_to_sleep_ratio": "Screen/Sleep Ratio",
        "addicted_label": "Addicted (Binary)",
    }

    section("🌡️ Full Correlation Heatmap")
    corr = df[num_cols].corr().round(2)
    corr_renamed = corr.rename(columns=pretty_labels, index=pretty_labels)
    fig_heat = go.Figure(go.Heatmap(
        z=corr_renamed.values, x=corr_renamed.columns, y=corr_renamed.index,
        colorscale=[[0, "#ff6b6b"], [0.25, "#bf5af2"], [0.5, "#111827"], [0.75, "#00bcd4"], [1, "#00d4ff"]],
        zmid=0,
        text=corr_renamed.round(2).values, texttemplate="%{text}",
        textfont=dict(size=9, color="#e8eaf6"),
        hovertemplate="<b>%{y} × %{x}</b><br>r = %{z:.2f}<extra></extra>",
        colorbar=dict(tickfont=dict(color="#8892a4"), title=dict(text="r", font=dict(color="#8892a4"))),
    ))
    apply_layout(fig_heat, height=500)
    fig_heat.update_xaxes(tickangle=-35)
    st.plotly_chart(fig_heat, use_container_width=True)

    section("🔵 Interactive Scatter Explorer")
    col_f1, col_f2 = st.columns(2)
    with col_f1:
        x_var = st.selectbox("X Axis", num_cols[:-3], index=0,
                               format_func=lambda c: pretty_labels.get(c, c))
    with col_f2:
        y_var = st.selectbox("Y Axis", num_cols[:-3], index=1,
                               format_func=lambda c: pretty_labels.get(c, c))
    col_f3, col_f4 = st.columns(2)
    with col_f3:
        color_var = st.selectbox("Color by", ["addiction_level", "stress_level", "gender", "academic_work_impact"])
    with col_f4:
        size_var = st.selectbox("Size by", ["notifications_per_day", "app_opens_per_day",
                                              "daily_screen_time_hours", "weekend_screen_time"])

    color_maps = {"addiction_level": ADDICTION_COLORS, "stress_level": STRESS_COLORS,
                  "gender": GENDER_COLORS, "academic_work_impact": {"Yes": "#ff6b6b", "No": "#39ff14"}}
    sample_df = df.sample(min(2500, len(df)), random_state=7)
    fig_scatter = px.scatter(sample_df, x=x_var, y=y_var, color=color_var, size=size_var,
                              size_max=18, opacity=0.7, color_discrete_map=color_maps.get(color_var, {}),
                              labels={x_var: pretty_labels.get(x_var, x_var), y_var: pretty_labels.get(y_var, y_var)},
                              hover_data=["age", "gender", "addiction_level", "stress_level"],
                              trendline="ols")
    apply_layout(fig_scatter, height=460)
    st.plotly_chart(fig_scatter, use_container_width=True)

    section("🏆 Strongest Predictors of Addiction")
    corr_with_addiction = df[num_cols].corr()["addicted_label"].drop("addicted_label")
    corr_df = corr_with_addiction.reset_index()
    corr_df.columns = ["Feature", "Correlation"]
    corr_df["Feature"] = corr_df["Feature"].map(lambda x: pretty_labels.get(x, x))
    corr_df["Color"] = corr_df["Correlation"].apply(lambda v: "#39ff14" if v > 0 else "#ff6b6b")
    corr_df = corr_df.reindex(corr_df["Correlation"].abs().sort_values().index)
    fig_corr_bar = go.Figure(go.Bar(
        y=corr_df["Feature"], x=corr_df["Correlation"], orientation="h",
        marker=dict(color=corr_df["Color"], line=dict(color="#0a0e1a", width=1)),
        text=[f"{v:+.3f}" for v in corr_df["Correlation"]],
        textposition="outside", textfont=dict(color="#e8eaf6", size=10),
        hovertemplate="<b>%{y}</b><br>Correlation: %{x:.3f}<extra></extra>",
    ))
    fig_corr_bar.add_vline(x=0, line_color="#1f2d4a", line_width=1)
    apply_layout(fig_corr_bar, height=400)
    fig_corr_bar.update_layout(showlegend=False)
    st.plotly_chart(fig_corr_bar, use_container_width=True)

    section("🌐 3D: Sleep × Screen Time × Addiction Score")
    sample3d = df.sample(min(2000, len(df)), random_state=42)
    fig_3d = px.scatter_3d(sample3d,
                            x="daily_screen_time_hours", y="sleep_hours", z="addiction_score",
                            color="stress_level", color_discrete_map=STRESS_COLORS,
                            opacity=0.65, symbol="gender",
                            labels={"daily_screen_time_hours": "Screen Time (hrs)",
                                    "sleep_hours": "Sleep (hrs)", "addiction_score": "Addiction Score"},
                            hover_data=["age", "gender", "addiction_level"])
    fig_3d.update_layout(**PLOTLY_LAYOUT, height=540,
                          scene=dict(
                              xaxis=dict(backgroundcolor="rgba(14,20,34,0.95)", gridcolor="#1f2d4a",
                                         title="Screen Time (hrs)", titlefont=dict(color="#8892a4")),
                              yaxis=dict(backgroundcolor="rgba(14,20,34,0.95)", gridcolor="#1f2d4a",
                                         title="Sleep (hrs)", titlefont=dict(color="#8892a4")),
                              zaxis=dict(backgroundcolor="rgba(14,20,34,0.95)", gridcolor="#1f2d4a",
                                         title="Addiction Score", titlefont=dict(color="#8892a4")),
                              bgcolor="rgba(14,20,34,0.95)"))
    st.plotly_chart(fig_3d, use_container_width=True)

    section("💡 Key Insights")
    corr_matrix = df[num_cols].corr()
    insights_data = [
        ("📱", "Screen Time & Addiction",
         f"r = {corr_matrix.loc['daily_screen_time_hours','addiction_score']:.3f}",
         "Higher daily screen time is one of the strongest predictors of addiction severity.",
         "#ff6b6b"),
        ("😴", "Sleep & Addiction",
         f"r = {corr_matrix.loc['sleep_hours','addiction_score']:.3f}",
         "Addicted users tend to have disrupted sleep patterns, with less restorative sleep.",
         "#bf5af2"),
        ("💼", "Work/Study & Addiction",
         f"r = {corr_matrix.loc['work_study_hours','addiction_score']:.3f}",
         "Structured work/study time acts as a buffer against addictive phone behaviour.",
         "#39ff14"),
        ("📲", "Social Media & Addiction",
         f"r = {corr_matrix.loc['social_media_hours','addiction_score']:.3f}",
         "Social media hours are consistently elevated in Moderate and Severe addiction groups.",
         "#00d4ff"),
    ]

    insight_cards = [
        {"icon": icon, "label": f"{title} · {corr_val}", "value": "",
         "accent": accent}
        for icon, title, corr_val, desc, accent in insights_data
    ]

    # Use custom HTML for insight cards via components
    insight_html_parts = []
    for icon, title, corr_val, desc, accent in insights_data:
        insight_html_parts.append(f"""
        <div class="ins-card" style="border-top:3px solid {accent}">
            <div style="font-size:1.8rem;margin-bottom:.4rem">{icon}</div>
            <div style="font-size:1rem;font-weight:700;color:{accent};margin-bottom:.3rem">{title}</div>
            <div style="font-size:1.3rem;font-weight:900;color:#e8eaf6;margin-bottom:.3rem">{corr_val}</div>
            <div style="font-size:.8rem;color:#8892a4;line-height:1.5">{desc}</div>
        </div>""")

    insight_html = f"""
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;700;900&display=swap" rel="stylesheet">
    <style>
      * {{ margin:0; padding:0; box-sizing:border-box; font-family:'Inter',sans-serif; }}
      body {{ background:transparent; }}
      .ins-grid {{ display:flex; gap:12px; flex-wrap:wrap; padding:4px 0; }}
      .ins-card {{
          flex:1; min-width:200px;
          background:#141c2e; border:1px solid #1f2d4a;
          border-radius:12px; padding:16px 18px;
          box-shadow:0 8px 24px rgba(0,0,0,.5);
      }}
    </style>
    <div class="ins-grid">{"".join(insight_html_parts)}</div>
    """
    components.html(insight_html, height=200, scrolling=False)

# ─────────────────────────────────────────────────────────────────────────────
# Footer
# ─────────────────────────────────────────────────────────────────────────────
st.markdown("""
<hr class="fancy-divider">
<div style="text-align:center;color:#8892a4;font-size:.78rem;padding:.4rem 0 1rem">
    📱 SmartScreen Analytics &nbsp;·&nbsp; Streamlit + Plotly &nbsp;·&nbsp;
    Dataset: 7,500 Users &nbsp;·&nbsp; All metrics derived from actual data
</div>
""", unsafe_allow_html=True)
