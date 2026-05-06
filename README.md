<div align="center">

# 📱 SmartScreen Analytics

### A fully interactive, multi-page Streamlit dashboard for Smartphone Usage & Addiction Analysis

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.x-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io)
[![Plotly](https://img.shields.io/badge/Plotly-5.x-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)](https://plotly.com)
[![Pandas](https://img.shields.io/badge/Pandas-2.x-150458?style=for-the-badge&logo=pandas&logoColor=white)](https://pandas.pydata.org)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)

<br/>

![Dashboard Overview](https://img.shields.io/badge/Dataset-7%2C500%20Users-00d4ff?style=flat-square)
![Pages](https://img.shields.io/badge/Pages-5%20Interactive-bf5af2?style=flat-square)
![Charts](https://img.shields.io/badge/Charts-30%2B%20Plotly-ff6b6b?style=flat-square)

</div>

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Live Demo](#-live-demo)
- [Features](#-features)
- [Dataset](#-dataset)
- [Project Structure](#-project-structure)
- [Installation](#-installation)
- [Running the App](#-running-the-app)
- [Dashboard Pages](#-dashboard-pages)
- [Key Insights](#-key-insights)
- [Design System](#-design-system)
- [Tech Stack](#-tech-stack)
- [Future Improvements](#-future-improvements)
- [Documentation](#-documentation)

---

## 🗂️ Overview

**SmartScreen Analytics** is an end-to-end interactive business intelligence dashboard that analyses smartphone usage patterns and addiction levels across **7,500 users**. Built entirely in Python using Streamlit and Plotly, it transforms raw behavioural data into actionable visual intelligence across **5 thematic pages**, all governed by a unified set of global sidebar filters.

> **Problem it solves:** Static CSV files and summary tables cannot reveal the multi-dimensional, cross-segmented patterns hidden in behavioural data. This dashboard makes dynamic exploration instant — any stakeholder can isolate their population segment (age, gender, stress level, addiction level) and watch all 30+ charts update in real time.

---

## 🚀 Live Demo

```bash
# Clone and run in 3 commands
git clone <your-repo-url>
cd python_dataAnalyst
streamlit run app.py
```

Opens at → **http://localhost:8501**

---

## ✨ Features

| Feature | Detail |
|---------|--------|
| **5 Dashboard Pages** | Overview, Usage Patterns, Addiction Analysis, Demographics, Correlations |
| **12 KPI Cards** | Styled metric cards with vibrant accent borders — built via `components.html` |
| **30+ Interactive Charts** | All hover-enabled, zoomable Plotly charts |
| **Global Sidebar Filters** | Age range, Gender, Stress Level, Addiction Level — all pages update simultaneously |
| **Dark Midnight Theme** | Custom CSS injected via `st.markdown()` with vibrant accent palette |
| **3D Scatter Plot** | Sleep × Screen Time × Addiction Score coloured by stress level |
| **Radar Chart** | Addicted vs Non-Addicted 7-dimension behaviour profile |
| **Sunburst Chart** | Gender × Stress × Addiction hierarchical drill-down |
| **OLS Trendlines** | Linear regression overlays on scatter plots via `statsmodels` |
| **Feature Engineering** | 5 derived columns including `age_group`, `screen_to_sleep_ratio`, `addiction_score` |
| **Performance Caching** | `@st.cache_data` ensures the CSV is read only once per session |

---

## 📦 Dataset

**File:** `Smartphone_Usage_And_Addiction_Analysis_7500_Rows.csv`  
**Shape:** 7,500 rows × 16 columns  
**Missing values:** `addiction_level` NaN → mapped to `"None"` (non-addicted)

### Column Reference

| Column | Type | Range / Values | Description |
|--------|------|----------------|-------------|
| `transaction_id` | String | TXN00001–TXN07500 | Unique transaction ID |
| `user_id` | String | U00001–U07500 | Unique user ID |
| `age` | Integer | 18–35 | User age in years |
| `gender` | String | Male / Female / Other | Self-reported gender |
| `daily_screen_time_hours` | Float | 0.5–14 hrs | Total daily screen time |
| `social_media_hours` | Float | 0–8 hrs | Time on social media |
| `gaming_hours` | Float | 0–6 hrs | Time gaming on smartphone |
| `work_study_hours` | Float | 0–8 hrs | Time on work/educational apps |
| `sleep_hours` | Float | 3–10 hrs | Average nightly sleep |
| `notifications_per_day` | Integer | 0–300+ | Daily push notifications |
| `app_opens_per_day` | Integer | 0–250+ | Daily app open count |
| `weekend_screen_time` | Float | 0.5–16 hrs | Screen time on weekends |
| `stress_level` | String | Low / Medium / High | Self-reported stress level |
| `academic_work_impact` | String | Yes / No | Phone use impacts work/study |
| `addiction_level` | String | None / Mild / Moderate / Severe | Addiction severity class |
| `addicted_label` | Integer | 0 / 1 | Binary addiction flag |

### Feature Engineering (in `app.py`)

```python
df["age_group"]           = pd.cut(df["age"], bins=[17,21,25,29,35], labels=["18–21","22–25","26–29","30–35"])
df["total_leisure_hours"] = df["social_media_hours"] + df["gaming_hours"]
df["screen_to_sleep_ratio"] = df["daily_screen_time_hours"] / df["sleep_hours"]
df["addiction_score"]     = df["addiction_level"].map({"None":0,"Mild":1,"Moderate":2,"Severe":3})
df["stress_score"]        = df["stress_level"].map({"Low":1,"Medium":2,"High":3})
```

---

## 📁 Project Structure

```
python_dataAnalyst/
│
├── app.py                                          # 🚀 Main Streamlit dashboard (~550 lines)
├── generate_docs.py                                # 📝 Script to build the .docx documentation
│
├── Smartphone_Usage_And_Addiction_Analysis_        # 📊 Raw dataset (7,500 rows)
│   7500_Rows.csv
│
├── SmartScreen_Analytics_Interview_                # 📄 Generated interview documentation
│   Documentation.docx
│
└── README.md                                       # 📋 This file
```

---

## ⚙️ Installation

### Prerequisites

- Python 3.9 or higher
- `pip` package manager

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd python_dataAnalyst
```

### 2. (Recommended) Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate        # macOS / Linux
# venv\Scripts\activate         # Windows
```

### 3. Install dependencies

```bash
pip install streamlit plotly pandas numpy statsmodels python-docx
```

Or with a requirements file:

```bash
pip install -r requirements.txt
```

<details>
<summary>📄 requirements.txt contents</summary>

```
streamlit>=1.30.0
plotly>=5.18.0
pandas>=2.0.0
numpy>=1.24.0
statsmodels>=0.14.0
python-docx>=1.1.0
```

</details>

---

## ▶️ Running the App

```bash
streamlit run app.py
```

The dashboard opens automatically at **http://localhost:8501**

> **Tip:** To run on a custom port:
> ```bash
> streamlit run app.py --server.port 8502
> ```

---

## 📊 Dashboard Pages

### 🏠 Page 1 — Overview & KPIs

> *"What is the overall health of smartphone usage across the user base?"*

- **12 KPI cards** in 2 rows: Avg Screen Time, Addiction Rate, Avg Sleep, Avg Notifications/Day, Avg App Opens/Day, Severe Addiction %, and activity breakdowns
- **Addiction Level Donut Chart** — proportion of None / Mild / Moderate / Severe
- **Stress Level Bar Chart** — Low / Medium / High counts with semantic colours
- **Gender Split Donut** — three-way gender distribution
- **Screen Time Histogram** — distribution with mean line marker

---

### 📊 Page 2 — Usage Patterns

> *"How do users split their time, and does weekday behaviour differ from weekend?"*

- **Screen time range slider** — page-level filter for deep dives
- **Activity Horizontal Bar** — avg Social Media vs Gaming vs Work/Study
- **Box Plots** — weekday and weekend screen time by selected group (gender / stress / addiction / academic impact)
- **Stacked Bar by Age Group** — activity decomposition across 4 age cohorts
- **Scatter: Weekday vs Weekend** — OLS trendline confirms habitual (not compensatory) usage
- **Scatter: Notifications vs App Opens** — engagement intensity correlation
- **Violin Plot: Sleep by Age × Addiction** — sleep distribution shifts with addiction severity

---

### 🧠 Page 3 — Addiction Analysis

> *"Who is addicted, how severely, and what drives it?"*

- **6 addiction-specific KPI cards** — addicted count, avg screen time, sleep, social media, gaming
- **Stacked Bar: Addiction by Stress** — High-stress users disproportionately cluster in Severe
- **Box Plot: Screen Time by Addiction Level** — monotonic rise from None → Severe
- **Radar Chart** — 7-dimension behaviour profile: Addicted vs Non-Addicted
- **Gradient Bar: Addiction Rate by Age Group** — green→amber→red gradient encoding
- **Grouped Bar: Addiction by Gender** — gender-stratified severity breakdown
- **Grouped Bar: Academic Impact by Addiction** — productivity consequence of addiction

---

### 👥 Page 4 — Demographics

> *"How do age, gender, and other demographics shape behaviour?"*

- **Primary grouping selector** — dynamically regroups all charts (gender / age group / stress / addiction)
- **Overlapping Histogram** — age distribution by gender
- **Bar: User Count by Age Group** — confirms balanced group representation
- **6-Panel Subplot** — all key metrics by selected group in a single compact grid
- **Sunburst: Gender × Stress × Addiction** — nested hierarchical drill-down
- **Bar Charts: Notifications & App Opens** — digital engagement intensity by group

---

### 🔗 Page 5 — Correlations & Insights

> *"What statistical relationships exist, and which variables best predict addiction?"*

- **13×13 Correlation Heatmap** — full Pearson matrix with annotated r values
- **Interactive Scatter Explorer** — choose X, Y, colour variable, and bubble size
- **Predictor Ranking Bar** — all variables sorted by |r| with `addicted_label`
- **3D Scatter: Sleep × Screen × Addiction** — coloured by stress, shaped by gender
- **4 Insight Cards** — computed correlation values translated into plain English

---

## 🔍 Key Insights

> These findings are derived from the actual dataset — no mocks or placeholders.

1. **70.8% addiction rate** — over two-thirds of users meet addiction criteria; Severe cases alone represent ~32%
2. **Addicted users average 8.5 hrs/day** of screen time vs ~4.5–5 hrs for non-addicted users
3. **Sleep deficit is real** — addicted users average 6.8 hrs sleep; severely addicted users cluster below 6.5 hrs
4. **Social media > gaming** — social media hours correlate more strongly with addiction score than gaming hours
5. **High-stress users skew to Severe addiction** — stress and addiction form a self-reinforcing cycle
6. **Academic impact rises sharply** — from ~25% (non-addicted) to ~75%+ (severely addicted) reporting productivity loss
7. **Weekend usage is 20–30% higher** — and heavy weekday users are also heavy weekend users (habitual, not compensatory)
8. **30–35 age group has the highest addiction rate** — counter-intuitive; likely driven by work-phone entanglement

---

## 🎨 Design System

### Color Palette

| Token | Hex | Usage |
|-------|-----|-------|
| Background | `#0a0e1a` | App background (midnight) |
| Card background | `#141c2e` | KPI cards, chart containers |
| Electric Blue | `#00d4ff` | Primary accent, screen time metrics |
| Neon Green | `#39ff14` | Positive / safe states (low stress, non-addicted) |
| Coral Red | `#ff6b6b` | Warning / high risk (severe addiction, high stress) |
| Purple | `#bf5af2` | Secondary accent, gender (Female), sleep metrics |
| Amber | `#fbbf24` | Moderate / mid-tier conditions |
| Pink | `#f472b6` | Tertiary accent, academic impact |

### Typography

**Inter** (Google Fonts) — weights 300, 400, 500, 600, 700, 900

### KPI Card Architecture

KPI cards use `streamlit.components.v1.html()` to inject fully custom HTML/CSS inside an iframe, bypassing Streamlit's HTML sanitiser which blocks CSS custom properties.

---

## 🏗️ Tech Stack

| Library | Version | Role |
|---------|---------|------|
| **Streamlit** | 1.x | Web dashboard framework — reactive, Python-native, no JS required |
| **Plotly** | 5.x | Interactive charts: hover, zoom, 3D, sunburst, radar |
| **Pandas** | 2.x | Data ingestion, groupby aggregation, feature engineering |
| **NumPy** | 1.x | Array operations, random sampling for scatter subsets |
| **statsmodels** | 0.14+ | OLS regression backend for Plotly trendline='ols' |
| **streamlit.components.v1** | built-in | Custom HTML/CSS rendering for KPI cards |

### Why Streamlit over alternatives?

| | Streamlit | Dash | Flask + JS |
|--|-----------|------|------------|
| Prototype speed | ⚡ Hours | ⏱ Days | 🐢 Weeks |
| Python-only | ✅ | ✅ | ⚠️ |
| Callback model | Auto (rerun) | Manual decorators | Manual (AJAX) |
| Deployment | Streamlit Cloud | Heroku/GCP | Any server |

---

## 🚀 Future Improvements

| # | Enhancement | Value Added |
|---|-------------|-------------|
| 1 | **ML Prediction Engine** | XGBoost/Random Forest addiction risk scorer with SHAP waterfall explanations |
| 2 | **Real-Time Data Pipeline** | SQL/API backend with `st.cache_data(ttl=3600)` for live monitoring |
| 3 | **User Profile Lookup** | Individual user ID search with population benchmark comparison |
| 4 | **PDF Report Export** | Download current filtered view as a formatted PDF via ReportLab |
| 5 | **Time-Series Trends** | Longitudinal addiction rate tracking with z-score anomaly detection |

---

## 📄 Documentation

A comprehensive **interview-ready Word document** is included:

📂 `SmartScreen_Analytics_Interview_Documentation.docx`

Covers:
- ✅ 2-minute verbal pitch script
- ✅ Full dataset column dictionary
- ✅ Architecture decisions & library rationale
- ✅ Every chart explained (type chosen + insight revealed)
- ✅ 8 key findings in plain English
- ✅ 20 interview Q&As with model answers (Technical, Analytical, Behavioral)
- ✅ Quick-reference cheat sheet (20 key facts)

To regenerate the document:
```bash
python3 generate_docs.py
```

---

## 📜 License

This project is open-source under the [MIT License](LICENSE).

---

<div align="center">

**Built with ❤️ by Mahesh Chauhan**

*Python · Streamlit · Plotly · Pandas*

</div>
