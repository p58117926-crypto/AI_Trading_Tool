import streamlit as st
from data.nifty_data import get_nifty_data

st.set_page_config(page_title="AI Trading Dashboard", layout="wide")

st.title("📊 AI Trading Dashboard - Nifty 50")

data = get_nifty_data()

# Safety check
if data is None or data.empty:
    st.error("No data available")
    st.stop()

open_price = data["Open"].iloc[-1]
close_price = data["Close"].iloc[-1]
high = data["High"].iloc[-1]
low = data["Low"].iloc[-1]

# Metrics
col1, col2, col3, col4 = st.columns(4)

col1.metric("Open", round(open_price, 2))
col2.metric("Close", round(close_price, 2))
col3.metric("High", round(high, 2))
col4.metric("Low", round(low, 2))

st.divider()

# Chart
st.line_chart(data["Close"])

st.divider()

# --- SMART SIGNAL ENGINE ---
st.subheader("🔔 Smart Market Signal")

change = close_price - open_price
body = abs(change)
range_ = high - low

strength = (body / range_) * 100 if range_ != 0 else 0

st.write(f"📊 Trend Strength: {round(strength, 2)} %")

# Logic v2
if strength > 70 and change > 0:
    st.success("🔥 STRONG BUY ZONE")
    st.write("Momentum high + bullish trend")

elif strength > 70 and change < 0:
    st.error("🔥 STRONG SELL ZONE")
    st.write("Momentum high + bearish trend")

elif strength < 30:
    st.warning("⚪ NO TRADE ZONE (Sideways Market)")
    st.write("Avoid trading, market unclear")

else:
    st.info("🟡 WEAK TREND - WAIT FOR CONFIRMATION")# --- OI SYSTEM (SIMULATED STRUCTURE) ---
st.subheader("📊 OI (Options Intelligence) System")

# Fake but structured logic (for framework)
call_oi_change = (close_price - open_price) * 1000
put_oi_change = (open_price - close_price) * 1000

col1, col2 = st.columns(2)

col1.metric("Call OI Change", round(call_oi_change, 2))
col2.metric("Put OI Change", round(put_oi_change, 2))

# Market bias logic
st.subheader("📌 OI Based Bias")

if call_oi_change > put_oi_change:
    st.success("🟢 Bullish Bias (Call dominance)")
elif put_oi_change > call_oi_change:
    st.error("🔴 Bearish Bias (Put dominance)")
else:
    st.warning("⚪ Neutral / Sideways")# --- PCR (Put Call Ratio) SYSTEM ---
st.subheader("📊 PCR (Put Call Ratio)")

# Simulated OI values (framework level)
call_oi = abs((close_price - open_price) * 1000)
put_oi = abs((open_price - close_price) * 1200 + 500)

# PCR formula
pcr = put_oi / call_oi if call_oi != 0 else 0

st.write(f"📌 Call OI: {round(call_oi, 2)}")
st.write(f"📌 Put OI: {round(put_oi, 2)}")
st.write(f"📊 PCR Value: {round(pcr, 2)}")

# --- PCR Interpretation ---
st.subheader("📌 Market Sentiment (PCR Based)")

if pcr > 1.2:
    st.success("🟢 Bullish Market (Oversold / Buying expected)")
elif pcr < 0.8:
    st.error("🔴 Bearish Market (Overbought / Selling expected)")
else:
    st.warning("⚪ Neutral Market (Sideways / No clear trend)")# --- MAX PAIN SYSTEM (SIMULATED FRAMEWORK) ---
st.subheader("📊 Max Pain Analysis")

# Simulated strikes (framework logic)
strikes = [open_price - 200, open_price - 100, open_price,
           open_price + 100, open_price + 200]

# Fake OI distribution (for structure)
oi_values = [1500, 3000, 5000, 2800, 1200]

# Max Pain calculation (simple logic)
min_pain = min(oi_values)
max_pain_index = oi_values.index(min_pain)
max_pain_level = strikes[max_pain_index]

st.write("📌 Strike Levels:", strikes)
st.write("📌 OI Values:", oi_values)

st.success(f"🔥 Max Pain Level: {round(max_pain_level, 2)}")

# --- Price vs Max Pain ---
st.subheader("📌 Market Position vs Max Pain")

distance = close_price - max_pain_level

if abs(distance) < 50:
    st.info("⚪ Price near Max Pain (Expiry Magnet Zone)")
elif distance > 0:
    st.warning("📈 Price above Max Pain (Downward pressure possible)")
else:
    st.warning("📉 Price below Max Pain (Upward pressure possible)")# --- CONFIDENCE SCORE ENGINE ---
st.subheader("📊 Trade Confidence Score")

trend_score = 50 if close_price > open_price else 30
strength_score = min((abs(close_price - open_price) / (high - low)) * 100, 100) if (high - low) != 0 else 0

confidence = (trend_score + strength_score) / 2

st.write(f"📌 Confidence Score: {round(confidence, 2)} %")

if confidence > 70:
    st.success("🔥 HIGH CONFIDENCE TRADE")
elif confidence > 50:
    st.warning("🟡 MEDIUM CONFIDENCE")
else:
    st.error("⚪ LOW CONFIDENCE - AVOID TRADE")# --- TRADE ZONE MARKER ---
st.subheader("📍 Trade Zone Detection")

if high - low > open_price * 0.01:
    st.info("📊 Volatility High - Intraday Opportunity")
else:
    st.warning("⚪ Low Volatility - Choppy Market")# --- MOMENTUM ENGINE ---
st.subheader("🚀 Momentum Engine")

momentum = close_price - data["Close"].iloc[-2]

if momentum > 0:
    st.success("📈 Positive Momentum")
elif momentum < 0:
    st.error("📉 Negative Momentum")
else:
    st.warning("⚪ No Momentum")# --- SMART MONEY SYSTEM ---
st.subheader("🧠 Smart Money Concept Engine")

prev_high = data["High"].iloc[-2]
prev_low = data["Low"].iloc[-2]

# Liquidity sweep logic (simple version)
if close_price > prev_high:
    st.success("🔥 BUY SIDE LIQUIDITY TAKEN (Breakout / Trap potential)")
elif close_price < prev_low:
    st.error("🔥 SELL SIDE LIQUIDITY TAKEN (Breakdown / Trap potential)")
else:
    st.warning("⚪ Inside Range (Liquidity building)")# --- MARKET STRUCTURE (BOS) ---
st.subheader("📊 Market Structure")

recent_high = data["High"].max()
recent_low = data["Low"].min()

if close_price > recent_high * 0.995:
    st.success("📈 Potential BREAK OF STRUCTURE (Bullish)")
elif close_price < recent_low * 1.005:
    st.error("📉 Potential BREAK OF STRUCTURE (Bearish)")
else:
    st.info("🔄 No Structure Break")# --- FINAL SMART MONEY SIGNAL ---
st.subheader("🔔 Smart Money Signal")

if close_price > open_price and close_price > prev_high:
    st.success("🟢 STRONG BUY (SMC Confirmation)")

elif close_price < open_price and close_price < prev_low:
    st.error("🔴 STRONG SELL (SMC Confirmation)")

else:
    st.warning("⚪ NO CLEAR SMART MONEY SETUP")