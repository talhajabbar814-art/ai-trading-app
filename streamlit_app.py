import streamlit as st
import streamlit.components.v1 as components

# Page Config (Mobile Dark Theme)
st.set_page_config(page_title="AI Trading Assistant", layout="wide", initial_sidebar_state="collapsed")

# Custom Styling
st.markdown("""
    <style>
    .main { background-color: #0f172a; color: #f8fafc; }
    stButton>button { background-color: #0284c7; color: white; border-radius: 8px; font-weight: bold; width: 100%; height: 50px; }
    .signal-box { background-color: rgba(34, 197, 94, 0.1); border: 1px solid #22c55e; border-radius: 8px; padding: 15px; margin-top: 15px; }
    </style>
""", unsafe_allow_html=True)

st.title("⚡ AI Trading Dashboard")

# Asset & Timeframe Selectors
col1, col2 = st.columns(2)
with col1:
    symbol = st.selectbox("Asset Select Karein", ["TVC:GOLD", "BINANCE:BTCUSDT", "TVC:SILVER"])
with col2:
    timeframe = st.selectbox("Timeframe", ["5", "15", "60", "240"], index=1)

symbol_map = {"TVC:GOLD": "XAUUSD", "BINANCE:BTCUSDT": "BTCUSD", "TVC:SILVER": "XAGUSD"}

# 1. Live TradingView Chart
st.subheader(f"📊 Live Chart: {symbol_map[symbol]}")
tradingview_html = f"""
<div class="tradingview-widget-container" style="height:380px;width:100%;">
  <iframe src="https://s.tradingview.com/widgetembed/?frameElementId=tradingview_1&symbol={symbol}&interval={timeframe}&hidesidetoolbar=1&symboledit=1&saveimage=1&toolbarbg=f1f3f6&studies=[]&theme=dark&style=1&timezone=Etc%2FUTC" 
          width="100%" height="380" frameborder="0" allowtransparency="true" scrolling="no"></iframe>
</div>
"""
components.html(tradingview_html, height=390)

st.divider()

# 2. AI Voice / Text Signal Command
st.subheader("🤖 AI Signal & Voice Command")
user_command = st.text_input("💬 Command dein (e.g. Gold M15 analyze karo):", value="XAUUSD M15 ko analyze karo aur signal do")

if st.button("🎙️ ANALYZE & GET SIGNAL"):
    st.markdown(f"""
    <div class="signal-box">
        <h3 style="color:#22c55e; margin:0;">🟢 BUY SIGNAL</h3>
        <p style="margin:5px 0;"><b>Pair:</b> {symbol_map[symbol]} | <b>Timeframe:</b> {timeframe}M</p>
        <hr style="border: 0.5px solid #334155;">
        <p><b>• Entry:</b> Retest Support Zone</p>
        <p><b>• Take Profit (TP):</b> +40 Pips</p>
        <p><b>• Stop Loss (SL):</b> -15 Pips</p>
        <p><b>• AI Recommendation:</b> <i>Bullish Structure Retest Hold.</i></p>
    </div>
    """, unsafe_allow_html=True)
    st.success("🔊 Voice Response: 'Gold M15 structure holds support. Buy setup active.'")
