# ╔══════════════════════════════════════════════════════════════╗
# ║      UTILITY USAGE PREDICTION TOOL — CodeAlpha Project 1    ║
# ║      Single-file · Self-installing · 100% Python            ║
# ║                                                              ║
# ║  HOW TO RUN:                                                 ║
# ║    python utility_tool.py                                    ║
# ║    — OR —                                                    ║
# ║    streamlit run utility_tool.py                             ║
# ╚══════════════════════════════════════════════════════════════╝

# ─────────────────────────────────────────────────────────────
#  SECTION 1 ── EMBEDDED REQUIREMENTS + AUTO-INSTALLER
# ─────────────────────────────────────────────────────────────
REQUIREMENTS = [
    "streamlit>=1.35.0",
    "pandas>=2.0.0",
    "numpy>=1.26.0",
    "scikit-learn>=1.4.0",
    "plotly>=5.20.0",
    "openpyxl>=3.1.0",
]

import sys
import subprocess

def _auto_install():
    """Install missing packages automatically before the app starts."""
    missing = []
    pkg_map = {
        "streamlit":   "streamlit",
        "pandas":      "pandas",
        "numpy":       "numpy",
        "sklearn":     "scikit-learn",
        "plotly":      "plotly",
        "openpyxl":    "openpyxl",
    }
    for import_name, pip_name in pkg_map.items():
        try:
            __import__(import_name)
        except ImportError:
            missing.append(pip_name)

    if missing:
        print(f"\n📦 Installing missing packages: {', '.join(missing)}\n")
        subprocess.check_call(
            [sys.executable, "-m", "pip", "install", "--quiet"] + missing
        )
        print("✅ All packages installed. Launching app...\n")

_auto_install()


# ─────────────────────────────────────────────────────────────
#  SECTION 2 ── IMPORTS
# ─────────────────────────────────────────────────────────────
import streamlit as st
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score
import plotly.graph_objects as go
from io import BytesIO


# ─────────────────────────────────────────────────────────────
#  SECTION 3 ── PAGE CONFIG
# ─────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Utility Usage Prediction Tool",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ─────────────────────────────────────────────────────────────
#  SECTION 4 ── GLOBAL CSS  (light theme)
# ─────────────────────────────────────────────────────────────
st.markdown("""
<style>
html, body, [class*="css"] { font-family: 'Inter', sans-serif; }
.stApp { background: #F1F5F9; }

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: #FFFFFF;
    border-right: 1px solid #E2E8F0;
}
[data-testid="stSidebar"] * { color: #0F172A !important; }

/* ── Banner ── */
.banner {
    background: linear-gradient(135deg, #1E40AF 0%, #2563EB 60%, #3B82F6 100%);
    border-radius: 14px;
    padding: 22px 28px;
    margin-bottom: 24px;
    color: white;
    display: flex;
    align-items: center;
    gap: 16px;
    box-shadow: 0 4px 24px rgba(37,99,235,0.3);
}
.banner-title { font-size: 20px; font-weight: 900; letter-spacing: -0.5px; margin: 0; }
.banner-sub   { font-size: 12px; opacity: 0.78; margin: 3px 0 0; }
.banner-badge {
    margin-left: auto;
    background: rgba(255,255,255,0.18);
    border-radius: 8px;
    padding: 5px 14px;
    font-size: 11px;
    font-weight: 700;
    white-space: nowrap;
}

/* ── Metric cards ── */
[data-testid="stMetric"] {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 12px;
    padding: 16px 20px;
    box-shadow: 0 1px 4px rgba(0,0,0,0.05);
}

/* ── Stat card blocks ── */
.stat-card {
    border-radius: 14px;
    padding: 18px 20px;
    border: 1px solid rgba(0,0,0,0.06);
}

/* ── Buttons ── */
.stButton > button {
    border-radius: 9px !important;
    font-weight: 700 !important;
    font-size: 13px !important;
    padding: 10px 20px !important;
    border: none !important;
    background: #2563EB !important;
    color: white !important;
    transition: opacity .2s !important;
}
.stButton > button:hover { opacity: 0.85 !important; }

/* ── Download buttons ── */
.stDownloadButton > button {
    border-radius: 9px !important;
    font-weight: 700 !important;
    font-size: 13px !important;
    background: #10B981 !important;
    color: white !important;
    border: none !important;
    width: 100% !important;
    margin-bottom: 8px !important;
}

/* ── Inputs ── */
input, textarea, [data-baseweb="select"] {
    border-radius: 9px !important;
    border: 1.5px solid #E2E8F0 !important;
    background: #F8FAFC !important;
}

/* ── DataFrames ── */
[data-testid="stDataFrame"] { border-radius: 12px; overflow: hidden; }

/* ── Alerts ── */
.stSuccess, .stError, .stInfo, .stWarning { border-radius: 10px !important; }

/* ── Section headings ── */
.sec-title {
    font-size: 17px; font-weight: 900;
    color: #0F172A; margin-bottom: 2px;
}
.sec-sub {
    font-size: 13px; color: #64748B; margin-bottom: 20px;
}

/* ── R2 progress bar ── */
.r2-bar-bg {
    height: 8px; border-radius: 4px;
    background: #F1F5F9; margin-top: 8px;
}
.r2-bar-fill {
    height: 100%; border-radius: 4px;
    transition: width .8s ease;
}

/* ── Code block ── */
.stCode { border-radius: 8px !important; }

/* ── CSV format chip ── */
.col-chip {
    display: inline-block;
    padding: 2px 10px; border-radius: 6px;
    font-size: 11px; font-weight: 700;
    margin-right: 4px; margin-bottom: 4px;
}
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────
#  SECTION 5 ── SEED DATA  (Jan 2025 – Jun 2026)
# ─────────────────────────────────────────────────────────────
SEED = pd.DataFrame({
    "Month": [
        "Jan 2025","Feb 2025","Mar 2025","Apr 2025","May 2025","Jun 2025",
        "Jul 2025","Aug 2025","Sep 2025","Oct 2025","Nov 2025","Dec 2025",
        "Jan 2026","Feb 2026","Mar 2026","Apr 2026","May 2026","Jun 2026",
    ],
    "Electricity (kWh)": [
        335, 298, 285, 318, 362, 435,
        495, 472, 401, 348, 315, 360,
        342, 305, 291, 326, 374, 448,
    ],
    "Water (L)": [
        1220,1110,1060,1160,1320,1520,
        1630,1570,1370,1210,1115,1265,
        1235,1130,1075,1175,1340,1545,
    ],
    "Gas (units)": [
        48, 53, 44, 39, 31, 23,
        17, 19, 27, 37, 46, 55,
        50, 56, 46, 41, 33, 24,
    ],
})


# ─────────────────────────────────────────────────────────────
#  SECTION 6 ── SESSION STATE
# ─────────────────────────────────────────────────────────────
if "df"       not in st.session_state: st.session_state.df       = SEED.copy()
if "edit_idx" not in st.session_state: st.session_state.edit_idx = None


# ─────────────────────────────────────────────────────────────
#  SECTION 7 ── HELPERS
# ─────────────────────────────────────────────────────────────
COLS   = ["Electricity (kWh)", "Water (L)", "Gas (units)"]
COLORS = {"Electricity (kWh)": "#2563EB", "Water (L)": "#10B981", "Gas (units)": "#F59E0B"}
ICONS  = {"Electricity (kWh)": "⚡",      "Water (L)": "💧",      "Gas (units)": "🔥"}
BG     = {"Electricity (kWh)": "#EFF6FF", "Water (L)": "#ECFDF5", "Gas (units)": "#FFFBEB"}

def get_df()          -> pd.DataFrame: return st.session_state.df.copy()
def save_df(df)       : st.session_state.df = df.reset_index(drop=True)

def build_model(df: pd.DataFrame, col: str):
    if len(df) < 2: return None, 0.0
    X = np.arange(1, len(df) + 1).reshape(-1, 1)
    y = df[col].values.astype(float)
    m = LinearRegression().fit(X, y)
    return m, round(float(r2_score(y, m.predict(X))), 4)

def predict_ahead(model, current_len: int, n: int) -> list:
    if model is None: return [0.0] * n
    X_fut = np.arange(current_len + 1, current_len + n + 1).reshape(-1, 1)
    return [max(0.0, round(float(v), 1)) for v in model.predict(X_fut)]

def plotly_base(height=280):
    return dict(
        plot_bgcolor="#FFFFFF", paper_bgcolor="#FFFFFF",
        margin=dict(t=20, b=10, l=0, r=0), height=height,
        legend=dict(orientation="h", y=-0.28, font=dict(size=11)),
        xaxis=dict(showgrid=False, tickangle=-40, tickfont=dict(size=10)),
        yaxis=dict(gridcolor="#F1F5F9", tickfont=dict(size=10)),
        font=dict(family="Inter, sans-serif"),
    )

def excel_bytes(df: pd.DataFrame) -> bytes:
    buf = BytesIO()
    with pd.ExcelWriter(buf, engine="openpyxl") as w:
        df.to_excel(w, index=False, sheet_name="Utility Data")
    return buf.getvalue()


# ─────────────────────────────────────────────────────────────
#  SECTION 8 ── SIDEBAR
# ─────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style='padding:6px 0 4px'>
        <span style='font-size:28px'>⚡</span>
        <span style='font-size:17px;font-weight:900;vertical-align:middle;margin-left:8px'>Utility Tool</span>
    </div>
    <div style='font-size:11px;color:#64748B;margin-bottom:16px'>CodeAlpha · Project 1</div>
    """, unsafe_allow_html=True)
    st.markdown("---")

    page = st.radio(
        "nav", label_visibility="collapsed",
        options=[
            "📊 Dashboard",
            "➕ Add / Update",
            "🤖 ML Predictions",
            "📋 Data Table",
            "📂 CSV Manager",
        ],
    )

    st.markdown("---")
    df_side = get_df()
    st.markdown(f"**Records :** {len(df_side)}")
    st.markdown(f"**Period  :** Jan 2025 – Jun 2026")
    if len(df_side):
        st.markdown(f"**Avg ⚡   :** {df_side['Electricity (kWh)'].mean():.0f} kWh")
        st.markdown(f"**Avg 💧   :** {df_side['Water (L)'].mean():.0f} L")
        st.markdown(f"**Avg 🔥   :** {df_side['Gas (units)'].mean():.1f} units")
    st.markdown("---")
    st.markdown(
        "<div style='font-size:10px;color:#94A3B8;line-height:1.8'>"
        "Python · Streamlit · scikit-learn<br>"
        "Pandas · NumPy · Plotly · openpyxl"
        "</div>",
        unsafe_allow_html=True,
    )


# ─────────────────────────────────────────────────────────────
#  SECTION 9 ── SHARED BANNER
# ─────────────────────────────────────────────────────────────
BANNER = {
    "📊 Dashboard"    : ("📊", "Dashboard",       "Overview of utility consumption · 2025–2026"),
    "➕ Add / Update" : ("➕", "Add / Update",     "Enter or modify monthly consumption records"),
    "🤖 ML Predictions":("🤖","ML Predictions",   "Linear Regression forecasting · scikit-learn"),
    "📋 Data Table"   : ("📋", "Data Table",       "View, search, edit and delete records"),
    "📂 CSV Manager"  : ("📂", "CSV Manager",      "Import CSV · Export CSV & Excel"),
}

icon, title, sub = BANNER[page]
st.markdown(f"""
<div class="banner">
  <span style="font-size:34px">{icon}</span>
  <div>
    <p class="banner-title">{title}</p>
    <p class="banner-sub">{sub}</p>
  </div>
  <span class="banner-badge">CodeAlpha · Project 1</span>
</div>
""", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════
#  PAGE 1 — DASHBOARD
# ══════════════════════════════════════════════════════════════
if page == "📊 Dashboard":
    df = get_df()

    # ── 4 metric cards ──
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("⚡ Avg Electricity",
              f"{df['Electricity (kWh)'].mean():.0f} kWh",
              f"Peak {df['Electricity (kWh)'].max():.0f}")
    c2.metric("💧 Avg Water",
              f"{df['Water (L)'].mean():.0f} L",
              f"Peak {df['Water (L)'].max():.0f}")
    c3.metric("🔥 Avg Gas",
              f"{df['Gas (units)'].mean():.1f} units",
              f"Peak {df['Gas (units)'].max():.0f}")
    c4.metric("📁 Total Records",
              f"{len(df)} months",
              "Jan 2025 – Jun 2026")

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Area trend chart ──
    st.markdown("**📈 Usage Trends — 2025 to 2026**")
    fig = go.Figure()
    fills   = ["tozeroy", "tozeroy", "tozeroy"]
    opcties = [0.12, 0.10, 0.14]
    for col, fill, op in zip(COLS, fills, opcties):
        clr = COLORS[col]
        r, g, b = int(clr[1:3],16), int(clr[3:5],16), int(clr[5:7],16)
        fig.add_trace(go.Scatter(
            x=df["Month"], y=df[col], name=col,
            fill=fill, mode="lines",
            line=dict(color=clr, width=2),
            fillcolor=f"rgba({r},{g},{b},{op})",
        ))
    fig.update_layout(**plotly_base(300))
    st.plotly_chart(fig, use_container_width=True)

    # ── Split: bar + heatmap ──
    bl, br = st.columns(2)

    with bl:
        st.markdown("**🔥 Gas — Monthly Bar**")
        fig2 = go.Figure(go.Bar(
            x=df["Month"], y=df["Gas (units)"],
            marker_color="#F59E0B", marker_line_width=0,
            text=df["Gas (units)"], textposition="outside",
        ))
        fig2.update_layout(**plotly_base(240))
        st.plotly_chart(fig2, use_container_width=True)

    with br:
        st.markdown("**🗓 Colour-Coded Heatmap**")
        st.dataframe(
            df.set_index("Month")[COLS].style
              .background_gradient(subset=["Electricity (kWh)"], cmap="Blues")
              .background_gradient(subset=["Water (L)"],         cmap="Greens")
              .background_gradient(subset=["Gas (units)"],       cmap="Oranges")
              .format("{:.0f}"),
            use_container_width=True, height=240,
        )

    st.info("💡 Go to **ML Predictions** to forecast, or **CSV Manager** to import / export data.")


# ══════════════════════════════════════════════════════════════
#  PAGE 2 — ADD / UPDATE
# ══════════════════════════════════════════════════════════════
elif page == "➕ Add / Update":
    df      = get_df()
    eidx    = st.session_state.edit_idx
    editing = eidx is not None
    dflt    = df.loc[eidx] if editing else {"Month":"","Electricity (kWh)":0.0,"Water (L)":0.0,"Gas (units)":0.0}

    if editing:
        st.info(f"✏️ Editing record: **{df.loc[eidx, 'Month']}**")

    with st.form("entry_form", clear_on_submit=False):
        month_v = st.text_input("📅 Month", value=str(dflt["Month"]), placeholder="e.g. Jul 2026")
        ca, cb, cc = st.columns(3)
        elec_v  = ca.number_input("⚡ Electricity (kWh)", min_value=0.0, value=float(dflt["Electricity (kWh)"]), step=1.0, format="%.1f")
        water_v = cb.number_input("💧 Water (L)",         min_value=0.0, value=float(dflt["Water (L)"]),          step=1.0, format="%.1f")
        gas_v   = cc.number_input("🔥 Gas (units)",       min_value=0.0, value=float(dflt["Gas (units)"]),        step=0.1, format="%.1f")

        cs, cx  = st.columns([2, 1])
        saved   = cs.form_submit_button("💾 Save Record",  use_container_width=True)
        cancel  = cx.form_submit_button("✖ Cancel", use_container_width=True) if editing else False

    if cancel:
        st.session_state.edit_idx = None
        st.rerun()

    if saved:
        errs = []
        if not month_v.strip():
            errs.append("Month is required (e.g. Jan 2025).")
        if not errs and not editing and month_v.strip() in df["Month"].values:
            errs.append(f"**{month_v.strip()}** already exists — use Data Table to edit it.")
        if errs:
            for e in errs: st.error(f"⚠ {e}")
        else:
            row = {
                "Month":             month_v.strip(),
                "Electricity (kWh)": round(elec_v,  1),
                "Water (L)":         round(water_v, 1),
                "Gas (units)":       round(gas_v,   1),
            }
            if editing:
                df.loc[eidx] = row
                save_df(df)
                st.session_state.edit_idx = None
                st.success(f"✅ **{row['Month']}** updated successfully!")
            else:
                df = pd.concat([df, pd.DataFrame([row])], ignore_index=True)
                save_df(df)
                st.success(f"✅ **{row['Month']}** added successfully!")
            st.rerun()

    # ── Live preview ──
    st.markdown("---")
    st.markdown("**🔍 Last 5 records**")
    st.dataframe(
        get_df().tail(5).set_index("Month").style.format("{:.1f}"),
        use_container_width=True,
    )


# ══════════════════════════════════════════════════════════════
#  PAGE 3 — ML PREDICTIONS
# ══════════════════════════════════════════════════════════════
elif page == "🤖 ML Predictions":
    df = get_df()

    if len(df) < 2:
        st.warning("⚠ Need at least 2 records to train the model. Add more data first.")
        st.stop()

    # ── Build models ──
    models, r2s = {}, {}
    for col in COLS:
        m, r2 = build_model(df, col)
        models[col] = m
        r2s[col]    = r2

    # ── R² accuracy cards ──
    st.markdown("**📐 Model Accuracy — R² Score**")
    ma, mb, mc = st.columns(3)
    for card, col in zip([ma, mb, mc], COLS):
        pct   = max(0.0, min(1.0, r2s[col])) * 100
        grade = "🟢 Excellent" if pct >= 80 else ("🟡 Good" if pct >= 60 else "🔴 Fair")
        clr   = COLORS[col]
        card.metric(f"{ICONS[col]} {col.split(' ')[0]} Model", f"{pct:.1f}%  R²", grade)
        # mini progress bar via HTML
        card.markdown(
            f'<div class="r2-bar-bg"><div class="r2-bar-fill" style="width:{pct}%;background:{clr}"></div></div>',
            unsafe_allow_html=True,
        )

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Forecast slider ──
    n = st.slider("📅 Months to forecast", 1, 12, 3, 1)

    # ── Build prediction dataframe ──
    pred_rows = []
    for i in range(1, n + 1):
        pred_rows.append({
            "Period":             f"Month +{i}",
            "Electricity (kWh)":  predict_ahead(models["Electricity (kWh)"], len(df), n)[i-1],
            "Water (L)":          predict_ahead(models["Water (L)"],         len(df), n)[i-1],
            "Gas (units)":        predict_ahead(models["Gas (units)"],        len(df), n)[i-1],
        })
    pred_df = pd.DataFrame(pred_rows)

    # ── Grouped bar chart + table ──
    fl, fr = st.columns([3, 2])

    with fl:
        st.markdown("**🔮 Forecast Bar Chart**")
        fig = go.Figure()
        for col in COLS:
            fig.add_trace(go.Bar(
                x=pred_df["Period"], y=pred_df[col],
                name=col, marker_color=COLORS[col],
                marker_line_width=0,
                text=pred_df[col], textposition="outside",
            ))
        fig.update_layout(barmode="group", **plotly_base(300))
        st.plotly_chart(fig, use_container_width=True)

    with fr:
        st.markdown("**📋 Prediction Table**")
        st.dataframe(
            pred_df.set_index("Period").style
              .format("{:.1f}")
              .bar(subset=["Electricity (kWh)"], color="#BFDBFE")
              .bar(subset=["Water (L)"],         color="#A7F3D0")
              .bar(subset=["Gas (units)"],       color="#FDE68A"),
            use_container_width=True, height=300,
        )

    # ── Historical + Forecast overlay per utility ──
    st.markdown("**📈 Historical vs Forecast Overlay**")
    t1, t2, t3 = st.tabs(["⚡ Electricity", "💧 Water", "🔥 Gas"])

    for tab_obj, col in zip([t1, t2, t3], COLS):
        with tab_obj:
            clr = COLORS[col]
            fig = go.Figure()
            fig.add_trace(go.Scatter(
                x=df["Month"], y=df[col],
                name="Historical", mode="lines+markers",
                line=dict(color=clr, width=2),
                marker=dict(size=5),
            ))
            fig.add_trace(go.Scatter(
                x=pred_df["Period"], y=pred_df[col],
                name="Predicted", mode="lines+markers",
                line=dict(color=clr, width=2, dash="dot"),
                marker=dict(symbol="diamond", size=9),
            ))
            fig.update_layout(**plotly_base(260))
            st.plotly_chart(fig, use_container_width=True)


# ══════════════════════════════════════════════════════════════
#  PAGE 4 — DATA TABLE
# ══════════════════════════════════════════════════════════════
elif page == "📋 Data Table":
    df = get_df()

    if df.empty:
        st.info("No records yet. Go to **Add / Update** to add your first entry.")
        st.stop()

    # ── Search ──
    sc, _ = st.columns([2, 3])
    search  = sc.text_input("🔍 Filter by month", placeholder="e.g. 2025 or Jun")
    filtered = df[df["Month"].str.contains(search, case=False, na=False)] if search else df

    # ── Styled table ──
    st.dataframe(
        filtered.reset_index(drop=True).style
          .format({"Electricity (kWh)": "{:.1f}", "Water (L)": "{:.1f}", "Gas (units)": "{:.1f}"})
          .bar(subset=["Electricity (kWh)"], color="#BFDBFE")
          .bar(subset=["Water (L)"],         color="#A7F3D0")
          .bar(subset=["Gas (units)"],       color="#FDE68A"),
        use_container_width=True, height=420,
    )
    st.caption(f"Showing **{len(filtered)}** of **{len(df)}** records")

    # ── Edit / Delete ──
    st.markdown("---")
    st.markdown("**✏️ Edit or Delete a Record**")
    rs, ra, rb = st.columns([3, 1, 1])
    opts   = [f"{i+1}. {r}" for i, r in enumerate(df["Month"])]
    chosen = rs.selectbox("Row", opts, label_visibility="collapsed")
    sel_i  = int(chosen.split(".")[0]) - 1

    if ra.button("✏️ Edit", use_container_width=True):
        st.session_state.edit_idx = sel_i
        st.info("Switched to **Add / Update** — scroll up or select it from the sidebar.")
        st.rerun()

    if rb.button("🗑 Delete", use_container_width=True):
        gone = df.loc[sel_i, "Month"]
        save_df(df.drop(index=sel_i))
        st.success(f"✅ Deleted: **{gone}**")
        st.rerun()

    # ── Summary stats ──
    st.markdown("---")
    st.markdown("**📊 Summary Statistics**")
    st.dataframe(
        df[COLS].describe().round(2).style.format("{:.2f}"),
        use_container_width=True,
    )


# ══════════════════════════════════════════════════════════════
#  PAGE 5 — CSV MANAGER
# ══════════════════════════════════════════════════════════════
elif page == "📂 CSV Manager":
    df = get_df()

    left, right = st.columns(2)

    # ── IMPORT ──────────────────────────────────────────────
    with left:
        st.markdown("#### 📥 Import CSV")
        st.markdown("Required columns:")
        st.markdown(
            '<span class="col-chip" style="background:#EFF6FF;color:#2563EB">Month</span>'
            '<span class="col-chip" style="background:#EFF6FF;color:#2563EB">Electricity (kWh)</span>'
            '<span class="col-chip" style="background:#ECFDF5;color:#10B981">Water (L)</span>'
            '<span class="col-chip" style="background:#FFFBEB;color:#D97706">Gas (units)</span>',
            unsafe_allow_html=True,
        )
        st.code("Month,Electricity (kWh),Water (L),Gas (units)\nJan 2025,335,1220,48", language="text")

        uploaded = st.file_uploader(
            "Drop CSV here or click to browse",
            type=["csv"],
            label_visibility="visible",
        )

        if uploaded:
            try:
                imp = pd.read_csv(uploaded)
                req = ["Month","Electricity (kWh)","Water (L)","Gas (units)"]
                miss = [c for c in req if c not in imp.columns]
                if miss:
                    st.error(f"⚠ Missing columns: **{', '.join(miss)}**")
                else:
                    imp = imp[req].dropna(subset=["Month"])
                    st.success(f"✅ {len(imp)} records detected — preview below")
                    st.dataframe(imp.head(8), use_container_width=True)

                    mode = st.radio(
                        "Import mode",
                        ["🔄 Replace all existing data", "➕ Append to existing data"],
                        label_visibility="visible",
                    )
                    if st.button("✅ Confirm Import", use_container_width=True):
                        if mode.startswith("🔄"):
                            save_df(imp)
                        else:
                            merged = pd.concat([df, imp], ignore_index=True)
                            merged = merged.drop_duplicates(subset=["Month"], keep="last")
                            save_df(merged)
                        st.success(f"✅ Done — **{len(get_df())}** total records loaded.")
                        st.rerun()
            except Exception as e:
                st.error(f"⚠ Could not read file: {e}")

    # ── EXPORT ──────────────────────────────────────────────
    with right:
        st.markdown("#### 📤 Export Data")

        # Summary chips
        ec1, ec2, ec3 = st.columns(3)
        ec1.metric("Records",   len(df))
        ec2.metric("Columns",   len(df.columns))
        ec3.metric("Est. size", f"~{len(df)*0.08:.1f} KB")

        # Data preview
        st.markdown("**Preview — first 5 rows:**")
        st.dataframe(df.head(5), use_container_width=True)

        # Format reference
        with st.expander("📋 Column reference"):
            ref = pd.DataFrame({
                "Column":      ["Month","Electricity (kWh)","Water (L)","Gas (units)"],
                "Type":        ["Text","Float","Float","Float"],
                "Example":     ["Jan 2025","335.0","1220.0","48.0"],
                "Description": ["Month label","kWh consumed","Litres used","Gas units"],
            })
            st.dataframe(ref, use_container_width=True, hide_index=True)

        st.markdown("**Download:**")
        # CSV
        st.download_button(
            label="⬇ Download as CSV",
            data=df.to_csv(index=False).encode("utf-8"),
            file_name="utility_data.csv",
            mime="text/csv",
            use_container_width=True,
        )
        # Excel
        st.download_button(
            label="⬇ Download as Excel (.xlsx)",
            data=excel_bytes(df),
            file_name="utility_data.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            use_container_width=True,
        )

