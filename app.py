import pandas as pd, streamlit as st

st.set_page_config(page_title="Sylhet Heavy-Rain Risk (Backtest)", layout="wide")
st.title("Sylhet next-day heavy-rain risk: backtest viewer")
st.caption("Random Forest trained on 2000-2017 ERA5 reanalysis data, shown on held-out 2022-2025. "
           "This is a retrospective demo, not a live forecast. Heavy rain = >= 20 mm/day.")

df = pd.read_csv("test_predictions.csv", parse_dates=["date"]).set_index("date")
c1, c2 = st.columns([2, 1])
with c1:
    st.line_chart(df["predicted_prob_heavy_rain_next_day"])
with c2:
    day = st.date_input("Pick a date", df.index.min().date(), df.index.min().date(), df.index.max().date())
    r = df.loc[pd.Timestamp(day)]
    st.metric("Model risk score (next day)", f"{r.predicted_prob_heavy_rain_next_day:.2f}")
    st.write("Actual: heavy rain next day" if r.actual_heavy_next_day == 1 else "Actual: no heavy rain next day")
    st.write(f"Rain on selected day: {r.rain_today_mm:.1f} mm")
st.info("Scores are slightly overconfident; use them to rank days by risk, not as literal probabilities.")
