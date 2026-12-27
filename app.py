"""PhonePe Digital Payments dashboard. Run with: streamlit run app.py"""
import plotly.express as px
import streamlit as st

from phonepe_data import LAKH_CRORE, load, load_geojson, state_quarter

BLUES = ["#cce3fd", "#84b9f3", "#338ced", "#1757ac", "#0e3d7e"]
METRICS = {
    "Transaction value (₹ lakh crore)": "value",
    "Transaction count (crore)": "count_cr",
    "Registered users (lakh)": "users_l",
}

UNITS = {"value": "₹ lakh crore", "count_cr": "Crore", "users_l": "Lakh"}

st.set_page_config(page_title="PhonePe Digital Payments", layout="wide")


@st.cache_data
def get_states():
    df = state_quarter()
    df["value"] = df["amount"] / LAKH_CRORE
    df["count_cr"] = df["count"] / 1e7
    df["users_l"] = df["users"] / 1e5
    df["label"] = df["period"].astype(str)
    return df.drop(columns="period")


@st.cache_data
def get_districts():
    keys = ["state", "district", "year", "quarter"]
    df = load("map_transaction").drop(columns="period")
    users = load("map_user")[keys + ["registered_count"]]
    df = df.merge(users, on=keys, how="left")
    df["value"] = df["amount"] / LAKH_CRORE
    df["count_cr"] = df["count"] / 1e7
    df["users_l"] = df["registered_count"] / 1e5
    return df


@st.cache_data
def get_geojson():
    return load_geojson()


states, districts = get_states(), get_districts()

with st.sidebar:
    st.header("Filters")
    year = st.selectbox("Year", sorted(states["year"].unique(), reverse=True))
    available = sorted(states.loc[states["year"] == year, "quarter"].unique())
    quarter = st.selectbox("Quarter", ["All"] + [f"Q{q}" for q in available])
    metric_label = st.radio("Metric", list(METRICS))
    state = st.selectbox("State", ["All India"] + sorted(states["state"].unique()))

metric = METRICS[metric_label]
quarters = available if quarter == "All" else [int(quarter[1])]


def pick(df):
    return df[(df["year"] == year) & df["quarter"].isin(quarters)]


def total(df, by):
    """Sum flows over the period; registered users are a running total, so take the last quarter."""
    if metric == "users_l":
        df = df[df["quarter"] == max(quarters)]
    return df.groupby(by, as_index=False)[metric].sum()


st.title("PhonePe digital payments in India")
period_text = f"{year}" if quarter == "All" else f"{quarter} {year}"
if quarter == "All" and len(available) < 4:
    period_text += f" (Q1 to Q{max(available)} only)"
st.caption(f"{state} · {period_text} · Source: PhonePe Pulse")

scope = states if state == "All India" else states[states["state"] == state]
now = pick(scope)
last = now[now["quarter"] == max(quarters)]
users, merchants = last["users"].sum(), last["merchants"].sum()
tiles = st.columns(5)
tiles[0].metric("Value (₹ crore)", f"{now['amount'].sum() / 1e7:,.0f}")
tiles[1].metric("Transactions (crore)", f"{now['count_cr'].sum():,.1f}")
tiles[2].metric("Average transaction", f"₹{now['amount'].sum() / now['count'].sum():,.0f}")
tiles[3].metric("Registered users (lakh)", f"{users / 1e5:,.1f}")
tiles[4].metric("Users per merchant", f"{users / merchants:,.1f}" if merchants else "n/a")

left, right = st.columns([3, 2])
by_state = total(pick(states), "state")
with left:
    st.subheader(f"{metric_label} by state")
    fig = px.choropleth(by_state, geojson=get_geojson(), featureidkey="properties.ST_NM", locations="state",
                        color=metric, color_continuous_scale=BLUES, labels={metric: metric_label, "state": "State"})
    fig.update_geos(projection_type="mercator", lonaxis_range=[67.5, 98], lataxis_range=[6, 37.5],
                    visible=False, bgcolor="rgba(0,0,0,0)")
    fig.update_traces(marker_line_color="white", marker_line_width=0.5)
    fig.update_layout(height=560, margin=dict(l=0, r=0, t=0, b=0), coloraxis_colorbar_title_text="")
    st.plotly_chart(fig, key="map")

with right:
    columns = {"state": "State", "district": "District", metric: UNITS[metric]}
    st.subheader("Top 10 states")
    st.dataframe(by_state.nlargest(10, metric).rename(columns=columns).round(4), hide_index=True)
    st.subheader("Top 10 districts" + ("" if state == "All India" else f" in {state}"))
    pool = districts if state == "All India" else districts[districts["state"] == state]
    st.dataframe(total(pick(pool), ["district", "state"]).nlargest(10, metric).rename(columns=columns).round(4),
                 hide_index=True)

st.subheader(f"{metric_label} by quarter, {state}")
trend = scope.groupby("label", as_index=False)[metric].sum()
line = px.line(trend, x="label", y=metric, labels={"label": "Quarter", metric: UNITS[metric]})
line.update_traces(line=dict(color="#257de0", width=2))
line.update_layout(height=340, hovermode="x unified", margin=dict(l=0, r=0, t=10, b=0))
line.update_yaxes(rangemode="tozero")
st.plotly_chart(line, key="trend")
